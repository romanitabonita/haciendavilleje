#!/usr/bin/env python3
"""Page checker for the haciendavilleje static rebuild.

Usage
  check_pages.py /contacto/ /sugerencias/     check these page paths
  check_pages.py --group events --group info  check whole groups (repeatable)
  check_pages.py --all                        check every page in tools/pages.json
  check_pages.py --all --compare              also screenshot and score against the reference
  check_pages.py --selftest                   test the checker itself on a temp fixture

For each page it confirms
  1. site/<path>/index.html exists and has a header, a <main> and a footer;
  2. every local href/src/srcset resolves to a file in site/ (external links ignored);
  3. the visible text of <main> equals the visible text of the reference
     (_reference/html/<slug>.html, element div.content_inner), whitespace normalized.
     Skipped for pages flagged "placeholder": true in tools/pages.json.

Allowed text differences live in CHANGES.md under a heading "## <path>" (for example
"## /contacto/"). Inside that section, a bullet of the form
    - drop: "text that is in the live page but not in ours"
    - add: "text that is in our page but not in the live page"
is removed from the matching side before comparing. All other bullets are prose.

Exit 0 on pass, 1 on any failure (one line per failure).
"""
import argparse
import functools
import html
import http.server
import json
import re
import socketserver
import sys
import tempfile
import threading
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
WIDTHS = (375, 768, 1280, 1920)
SKIP_TAGS = {"script", "style", "noscript", "template", "head", "svg", "iframe"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Ctx:
    def __init__(self, root):
        self.root = Path(root)
        self.site = self.root / "site"
        self.ref = self.root / "_reference" / "html"
        self.changes = self.root / "CHANGES.md"
        self.pages = json.loads((self.root / "tools" / "pages.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- html helpers
class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.tags = set()

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        d = dict(attrs)
        for k in ("href", "src", "poster", "data-src"):
            if d.get(k):
                self.links.append(d[k])
        if d.get("srcset"):
            for part in d["srcset"].split(","):
                u = part.strip().split(" ")[0]
                if u:
                    self.links.append(u)
        if tag == "link" and d.get("rel") in ("canonical", "alternate"):
            pass


class TextExtractor(HTMLParser):
    """Visible text inside the first element matching a predicate."""

    def __init__(self, match):
        super().__init__(convert_charrefs=True)
        self.match = match
        self.depth = 0  # >0 while inside the target
        self.skip = 0
        self.parts = []
        self.found = False
        self.done = False

    def handle_starttag(self, tag, attrs):
        if self.done:
            return
        if self.depth == 0:
            if not self.found and self.match(tag, dict(attrs)):
                self.found = True
                self.depth = 1
            return
        if tag in VOID:
            if tag == "br":
                self.parts.append(" ")
            return
        self.depth += 1
        if tag in SKIP_TAGS or self.skip:
            self.skip += 1
        elif "hidden" in dict(attrs) or "display:none" in (dict(attrs).get("style") or "").replace(" ", ""):
            self.skip += 1
        elif tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "br", "tr", "td"):
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if self.depth == 0 or tag in VOID:
            return
        self.depth -= 1
        if self.skip:
            # approximate: a skipped subtree closes when depth returns; track via counter
            self.skip -= 1
        if self.depth == 0:
            self.done = True

    def handle_data(self, data):
        if self.depth and not self.skip and not self.done:
            self.parts.append(data)


def norm(text):
    return re.sub(r"\s+", " ", html.unescape(text).replace(" ", " ").replace("­", "")).strip()


def extract_text(markup, match):
    p = TextExtractor(match)
    p.feed(markup)
    return norm("".join(p.parts)) if p.found else None


def is_ref_main(tag, attrs):
    return tag == "div" and "content_inner" in (attrs.get("class") or "").split()


def is_site_main(tag, attrs):
    return tag == "main"


# ------------------------------------------------------------------- CHANGES.md
def allowed_diffs(ctx, path):
    """Return (drops, adds) for a page path from CHANGES.md."""
    drops, adds = [], []
    if not ctx.changes.exists():
        return drops, adds
    section = None
    for line in ctx.changes.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#{2,3}\s+(\S.*?)\s*$", line)
        if m:
            section = m.group(1)
            continue
        if section != path:
            continue
        b = re.match(r'^\s*[-*]\s+(drop|add):\s*"(.*)"\s*$', line)
        if b:
            (drops if b.group(1) == "drop" else adds).append(norm(b.group(2)))
    return drops, adds


# ----------------------------------------------------------------------- checks
def page_file(ctx, path):
    return ctx.site / path.strip("/") / "index.html" if path.strip("/") else ctx.site / "index.html"


def resolve_local(ctx, page_path, link):
    link = link.strip()
    if not link or link.startswith(("#", "mailto:", "tel:", "data:", "javascript:", "sms:", "whatsapp:")):
        return True
    if link.startswith("//") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", link):
        return True  # external
    parts = urlsplit(link)
    p = unquote(parts.path)
    if not p:
        return True
    if p.startswith("/"):
        target = ctx.site / p.lstrip("/")
    else:
        base = page_file(ctx, page_path).parent
        target = (base / p).resolve()
        try:
            target.relative_to(ctx.site.resolve())
        except ValueError:
            return False
    if target.is_dir():
        return (target / "index.html").is_file()
    return target.is_file()


def check_page(ctx, page):
    """Return a list of failure strings for one page entry."""
    path = page["path"]
    fails = []
    f = page_file(ctx, path)
    if not f.is_file():
        return [f"{path}: missing {f.relative_to(ctx.root)}"]
    markup = f.read_text(encoding="utf-8")
    lc = LinkCollector()
    lc.feed(markup)
    for need in ("header", "main", "footer"):
        if need not in lc.tags:
            fails.append(f"{path}: no <{need}> element")
    seen = set()
    for link in lc.links:
        if link in seen:
            continue
        seen.add(link)
        if not resolve_local(ctx, path, link):
            fails.append(f"{path}: broken local link {link}")
    if page.get("placeholder"):
        return fails
    ref_file = ctx.ref / f"{page['slug']}.html"
    if not ref_file.is_file():
        return fails + [f"{path}: reference html missing {ref_file.name}"]
    ref_text = extract_text(ref_file.read_text(encoding="utf-8"), is_ref_main)
    our_text = extract_text(markup, is_site_main)
    if ref_text is None:
        return fails + [f"{path}: no div.content_inner in reference"]
    if our_text is None:
        return fails + [f"{path}: no <main> text"]
    drops, adds = allowed_diffs(ctx, path)
    for d in drops:
        ref_text = norm(ref_text.replace(d, " "))
    for a in adds:
        our_text = norm(our_text.replace(a, " "))
    if ref_text != our_text:
        i = next((k for k, (x, y) in enumerate(zip(ref_text, our_text)) if x != y), min(len(ref_text), len(our_text)))
        fails.append(
            f"{path}: text differs at char {i} (ref {len(ref_text)} chars, site {len(our_text)}): "
            f"ref '...{ref_text[max(0, i - 25):i + 40]}' vs site '...{our_text[max(0, i - 25):i + 40]}'"
        )
    return fails


def select_pages(ctx, args):
    by_path = {p["path"]: p for p in ctx.pages}
    chosen, errors = [], []
    if args.all:
        chosen = list(ctx.pages)
    for g in args.group or []:
        hit = [p for p in ctx.pages if g in p.get("groups", [p["group"]])]
        if not hit:
            errors.append(f"unknown group {g}")
        chosen += hit
    for raw in args.paths:
        p = "/" + raw.strip("/") + "/" if raw.strip("/") else "/"
        if p in by_path:
            chosen.append(by_path[p])
        else:
            errors.append(f"unknown page path {raw}")
    out, seen = [], set()
    for p in chosen:
        if p["path"] not in seen:
            seen.add(p["path"])
            out.append(p)
    return out, errors


# ---------------------------------------------------------------------- compare
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(directory):
    handler = functools.partial(QuietHandler, directory=str(directory))
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    srv.daemon_threads = True
    srv.allow_reuse_address = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def pixel_score(a_path, b_path, side_path):
    """Return (diff_percent, ref_size, site_size) and write a side-by-side image."""
    from PIL import Image, ImageChops

    a = Image.open(a_path).convert("RGB")
    b = Image.open(b_path).convert("RGB")
    h = min(a.height, b.height)
    ca, cb = a.crop((0, 0, a.width, h)), b.crop((0, 0, b.width, h))
    if ca.size != cb.size:
        cb = cb.resize(ca.size)
    diff = ImageChops.difference(ca, cb).convert("L")
    px = diff.point(lambda v: 255 if v > 32 else 0)
    hist = px.histogram()
    pct = 100.0 * hist[255] / (ca.width * ca.height)
    top = 4000  # keep side-by-side images reasonable
    side = Image.new("RGB", (a.width + b.width + 20, min(max(a.height, b.height), top)), (255, 0, 255))
    side.paste(a.crop((0, 0, a.width, min(a.height, top))), (0, 0))
    side.paste(b.crop((0, 0, b.width, min(b.height, top))), (a.width + 20, 0))
    side.save(side_path)
    return pct, a.size, b.size


LOAD_ALL_IMAGES = """async () => {
  const wait = img => img.complete && img.naturalWidth ? null :
    new Promise(r => { img.onload = img.onerror = r; setTimeout(r, 15000); });
  document.querySelectorAll('img[loading=lazy]').forEach(img => { img.loading = 'eager'; });
  await Promise.all([...document.images].map(wait));
  for (let i = 0; i < 2; i++) {  // retry any image the local test server dropped
    const broken = [...document.images].filter(img => img.currentSrc && !img.naturalWidth);
    if (!broken.length) break;
    broken.forEach(img => { const s = img.src; img.src = ''; img.src = s; });
    await Promise.all(broken.map(wait));
  }
}"""


def load_baseline(ctx):
    f = ctx.root / "tools" / "compare-baseline.json"
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def run_compare(ctx, pages):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return ["--compare needs playwright (pip install playwright; playwright install chromium)"]
    out_dir = ctx.root / "_reference" / "compare"
    out_dir.mkdir(parents=True, exist_ok=True)
    shots = ctx.root / "_reference" / "screenshots"
    srv = serve(ctx.site)
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    rows, fails = [], []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for page in pages:
                for w in WIDTHS:
                    png = out_dir / f"{page['slug']}-{w}.png"
                    try:
                        pg = browser.new_page(viewport={"width": w, "height": 900})
                        pg.goto(base + page["path"], wait_until="load", timeout=60000)
                        # lazy images below the fold never load in a full-page shot; load them all first
                        pg.evaluate(LOAD_ALL_IMAGES)
                        pg.evaluate("document.fonts.ready")
                        pg.wait_for_timeout(300)
                        pg.screenshot(path=str(png), full_page=True)
                        pg.close()
                    except Exception as e:  # noqa: BLE001
                        fails.append(f"{page['path']}: screenshot at {w} failed: {str(e)[:80]}")
                        continue
                    ref = shots / f"{page['slug']}-{w}.png"
                    if not ref.is_file():
                        rows.append((page["slug"], w, "no reference", "", ""))
                        continue
                    side = out_dir / f"{page['slug']}-{w}-side.png"
                    try:
                        pct, rs, ss = pixel_score(ref, png, side)
                        rows.append((page["slug"], w, f"{pct:.1f}%", f"{rs[0]}x{rs[1]}", f"{ss[0]}x{ss[1]}"))
                    except ImportError:
                        rows.append((page["slug"], w, "n/a (Pillow missing)", "", ""))
            browser.close()
    finally:
        srv.shutdown()
    base_scores = load_baseline(ctx)
    lines = [
        "# Compare report",
        "",
        "Pixel difference is the share of pixels that differ by more than 32/255 (gray) over the top rows both",
        "screenshots have in common (side-by-side images stop at 4000 px). Lower is closer. Full-page height",
        "differences are shown in the size columns. Left side of each side-by-side image is the live reference,",
        "right side is the rebuild. \"Before\" is the score before the NL.10 fidelity pass (tools/compare-baseline.json).",
        "",
        "| page | width | before | after | reference size | rebuild size | side by side |",
        "|---|---|---|---|---|---|---|",
    ]
    for slug, w, score, rs, ss in rows:
        b = base_scores.get(f"{slug}-{w}")
        before = f"{b:.1f}%" if isinstance(b, (int, float)) else ""
        lines.append(f"| {slug} | {w} | {before} | {score} | {rs} | {ss} | [{slug}-{w}-side.png]({slug}-{w}-side.png) |")
    notes = ctx.root / "tools" / "compare-notes.md"
    if notes.is_file():
        lines += ["", notes.read_text(encoding="utf-8").rstrip("\n")]
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"compare report: {(out_dir / 'report.md').relative_to(ctx.root)} ({len(rows)} rows)")
    return fails


# --------------------------------------------------------------------- selftest
def selftest():
    ok = True

    def expect(name, cond):
        nonlocal ok
        print(("ok   " if cond else "FAIL ") + name)
        ok = ok and cond

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "tools").mkdir()
        (root / "_reference" / "html").mkdir(parents=True)
        shell = "<html><head><title>t</title></head><body><header>h</header>{main}<footer>f</footer></body></html>"

        def ref(slug, inner):
            (root / "_reference" / "html" / f"{slug}.html").write_text(
                f'<html><body><div class="header">x</div><div class="content_inner"><script>var a=1;</script>{inner}</div></body></html>',
                encoding="utf-8",
            )

        def site(path, main):
            d = root / "site" / path.strip("/")
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(shell.format(main=f"<main>{main}</main>"), encoding="utf-8")

        pages = [
            {"path": "/", "slug": "index", "group": "home", "groups": ["home"], "placeholder": False},
            {"path": "/a/", "slug": "a", "group": "info", "groups": ["info"], "placeholder": False},
            {"path": "/b/", "slug": "b", "group": "info", "groups": ["info"], "placeholder": False},
            {"path": "/c/", "slug": "c", "group": "info", "groups": ["info"], "placeholder": True},
            {"path": "/d/", "slug": "d", "group": "info", "groups": ["info"], "placeholder": False},
            {"path": "/e/", "slug": "e", "group": "info", "groups": ["info"], "placeholder": False},
        ]
        (root / "tools" / "pages.json").write_text(json.dumps(pages), encoding="utf-8")
        (root / "site").mkdir()
        (root / "site" / "img.png").write_bytes(b"x")
        ref("index", "<h1>Hola   mundo</h1><p>texto\n uno</p>")
        site("/", '<h1>Hola mundo</h1>\n<p>texto uno</p><img src="/img.png"><a href="https://example.com/x"></a><a href="/a/"></a>')
        ref("a", "<p>uno</p><p>dos</p>")
        site("/a/", "<p>uno</p>")  # text differs
        ref("b", "<p>uno</p><p>extra aviso</p>")
        site("/b/", '<p>uno</p><a href="/nope/"></a>')  # broken link and text mismatch
        site("/c/", "")  # placeholder: text skipped
        ref("d", "<p>uno</p><p>mapa roto</p>")
        site("/d/", "<p>uno</p><p>nuevo</p>")  # allowed through CHANGES
        (root / "CHANGES.md").write_text(
            '# CHANGES\n\n## /d/\n\n- drop: "mapa roto"\n- add: "nuevo"\n', encoding="utf-8"
        )
        # /e/ has no site file
        ctx = Ctx(root)
        byp = {p["path"]: p for p in ctx.pages}
        expect("good page passes (links, entities, whitespace, script ignored)", check_page(ctx, byp["/"]) == [])
        r = check_page(ctx, byp["/a/"])
        expect("text mismatch is reported", len(r) == 1 and "text differs" in r[0])
        r = check_page(ctx, byp["/b/"])
        expect("broken link is reported", any("broken local link /nope/" in x for x in r))
        expect("placeholder skips text comparison", check_page(ctx, byp["/c/"]) == [])
        expect("CHANGES.md drop/add are honored", check_page(ctx, byp["/d/"]) == [])
        r = check_page(ctx, byp["/e/"])
        expect("missing page is reported", len(r) == 1 and "missing" in r[0])
        ns = argparse.Namespace(all=False, group=["info"], paths=["/"])
        sel, errs = select_pages(ctx, ns)
        expect("group and path selection", len(sel) == 6 and not errs)
        sel, errs = select_pages(ctx, argparse.Namespace(all=False, group=["zzz"], paths=["/nope/"]))
        expect("unknown group and path are errors", len(errs) == 2)
    print("selftest " + ("passed" if ok else "FAILED"))
    return 0 if ok else 1


# ------------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", help="page paths such as /contacto/")
    ap.add_argument("--group", action="append", help="home, contact, gallery, events, info, posts, category (repeatable)")
    ap.add_argument("--all", action="store_true", help="check every page")
    ap.add_argument("--compare", action="store_true", help="screenshot and score against the reference")
    ap.add_argument("--selftest", action="store_true", help="test the checker on a temp fixture")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    ctx = Ctx(ROOT)
    pages, errors = select_pages(ctx, args)
    if not pages and not errors:
        errors.append("no pages selected (give paths, --group or --all)")
    fails = list(errors)
    for page in pages:
        fails += check_page(ctx, page)
    if args.compare and pages:
        fails += run_compare(ctx, pages)
    for f in fails:
        print("FAIL " + f)
    if not fails:
        print(f"PASS {len(pages)} page(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
