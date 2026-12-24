# haciendavilleje

Static rebuild of http://haciendavilleje.com/ (was WordPress, Stockholm theme). Plain HTML, CSS and JS.

- `src/pages/<slug>.html` main content of each page; `src/partials/` shared head, header, side menu, footer; `src/layout.html` page shell.
- `src/static/` copied as is into `site/` (assets, uploads). Put new images under `src/static/wp-content/uploads/` with their original paths.
- `tools/pages.json` page list and groups; `tools/build.py` builds `site/` (committed deploy output); `tools/check_pages.py` checks pages (`--all`, `--group`, `--compare`, `--selftest`).
- `vercel.json` serves `site/` with trailing slashes. Never edit `site/` by hand; run `python3 tools/build.py`.
- `CHANGES.md` lists every deliberate difference from the live site.
