#!/usr/bin/env python3
"""Assemble src/ into site/ (plain static output, one folder per URL path).

src/layout.html          page shell
src/partials/*.html      head, header, sidemenu, footer ({{>name}})
src/pages/<slug>.html    main content of each page (slug from tools/pages.json)
src/static/              copied as-is into site/ (assets/, wp-content/uploads/ ...)
tools/pages.json         page list: path, slug, title, description, header, ...
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
SITE = ROOT / "site"


def load_pages():
    return json.loads((ROOT / "tools" / "pages.json").read_text(encoding="utf-8"))


def expand(tpl, partials):
    return re.sub(r"\{\{>(\w+)\}\}", lambda m: partials[m.group(1)], tpl)


def render(page, layout, partials, content):
    text = expand(layout, partials)
    # current-page marker for menu items: {{cur:/path/}}
    def cur(m):
        return "active" if m.group(1) == page["path"] else ""
    text = re.sub(r"\{\{cur:([^}]+)\}\}", cur, text)
    body_class = "home" if page["group"] == "home" else page["group"]
    values = {
        "title": html.escape(page["title"], quote=True),
        "description": html.escape(page.get("description", ""), quote=True),
        "header": page.get("header", "solid"),
        "body_class": "page-" + page["slug"] + " " + body_class,
        "content_top": " content_top_margin" if page.get("header", "solid") == "solid" else "",
    }
    for k, v in values.items():
        text = text.replace("{{" + k + "}}", v)
    text = text.replace("{{content}}", content)
    left = re.findall(r"\{\{[^}]+\}\}", text)
    if left:
        raise SystemExit(f"unresolved placeholders in {page['path']}: {left}")
    return re.sub(r"[ \t]+\n", "\n", text)


def main():
    pages = load_pages()
    layout = (SRC / "layout.html").read_text(encoding="utf-8")
    partials = {p.stem: p.read_text(encoding="utf-8").rstrip("\n") for p in (SRC / "partials").glob("*.html")}
    for need in ("head", "header", "sidemenu", "footer"):
        if need not in partials:
            raise SystemExit(f"missing partial {need}.html")
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    if (SRC / "static").exists():
        shutil.copytree(SRC / "static", SITE, dirs_exist_ok=True)
    for page in pages:
        src = SRC / "pages" / f"{page['slug']}.html"
        if not src.exists():
            raise SystemExit(f"missing page source {src.relative_to(ROOT)}")
        out = SITE / page["path"].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(page, layout, partials, src.read_text(encoding="utf-8").strip("\n")), encoding="utf-8")
    (SITE / ".gitkeep").unlink(missing_ok=True)
    print(f"built {len(pages)} pages into {SITE.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
