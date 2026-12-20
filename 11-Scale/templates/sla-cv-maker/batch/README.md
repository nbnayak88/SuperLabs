# sla-cv-maker batch generator (78 domain CVs)

Builds, for 6 domains x 12 streams plus 6 domain-wide CVs: a two-page Word CV (template edited in place), PDF, 7-slide PowerPoint, interactive web page and one hub page.

- `data.py`: the 72 streams (id, name, banner topic, products, six capabilities, integration hook). Source of stream names: `mappings/*.json` in this repo.
- `gen.py`: content generator. Needs `CV_BASE_CONTENT`, the owner's common CV content in the `S|/J|/L|/B|` line format (kept locally, not in this repo because it names clients).
- `bld.py`: edits the navy-banner template XML in place and sets the two contact emails.
- `run.py`: builds all, converts with LibreOffice in one batch, measures pages and page-2 fill, tunes the number of filler bullets until every CV is exactly 2 pages with page 2 at least 80% full.
- `ppt.py`, `publish.py`, `hub.py`: PowerPoint, per-CV folders and pages, hub page. `pw_test.py`: Playwright smoke test.
