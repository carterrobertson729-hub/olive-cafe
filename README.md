# The Olive Cafe sample site
Edit content/site.json and content/menu_all.json (or the Google Sheet, below), then run python3 build.py. noindex tag is in build.py.

## Google Sheet editor
`content/menu_all.json` + `content/site.json` are the saved content. If `sheet.json` holds a `sheet_id`, `build.py`
reads the owner's Google Sheet (tabs Menu, Groups, Info) through `sheet_loader.py` and uses it instead. Setup: `docs/SHEET-SETUP.md`. Owner instructions: `docs/OWNER-GUIDE.md`. Regenerate the sheet CSVs with `python3 tools/export_sheet.py`. Netlify runs `python3 build.py` (see `netlify.toml`).
