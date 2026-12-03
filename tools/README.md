# Build tools for the SugarAI service pages

- Page content: impl.py, migr.py, pages6.py plus extras6*.py layers; Proven rows in proven_all.py.
- Rebuild all docs and HTML: `python3 tools/build_all.py` (writes to "Service Pages/" and previews to build/).
- Screenshots: `node tools/shots.js build/jobs.json` (needs Playwright), then convert *-page-*.png to JPG.
- Note: call extras6d.apply() only once per process; it appends text each time it runs.
