# Runbook (SLA-20B-04)
Operations Optimization Lab (OOL). Edition 1H.2027, revised every 6 months. About 20 hours, 32 labs, each with admin side, operations side, process execution, a paper simulation that walks five stages, practice exercise with answer and role training plan.

**Worked example:** operating a digital adoption platform (DAP), with SAP Enable Now as the focus and WalkMe and Whatfix as comparators. The book stays product-agnostic.

**Five stages in every lab:** 1 Plan and architecture, 2 Provision users and access, 3 Author content, 4 Integrate and deliver in-app help, 5 Operate, track and coordinate rollout.

**"Do You Know?" trivia (Dec 2026):** every lab ends with one verified fact and prints its source. The facts are in `spec.json` under each lab's `trivia` key. The shared builder does not print that key yet, so a plain rebuild leaves the boxes out.

- `index.html` + `assets/`: online edition (embed-ready)
- `Runbook-1H.2027.pdf`: print edition (rebuilt for this edition)
- `Runbook-1H.2027.docx`, `.pptx`: older editions, still on the earlier (non-DAP) content; not rebuilt in this pass
- `spec.json`: source for the shared builder (`../builder/scripts/build.py`)

## Verify before print
- Gartner: *Market Guide for Digital Adoption Platforms*, latest seen 31 Aug 2026 (earlier: 3 Sep 2025, 17 Sep 2024). Check for a newer edition. The Gartner Peer Insights DAP page (checked Dec 2026) lists WalkMe and Whatfix and does not list SAP Enable Now.
- SAP: SAP's product page says SAP Enable Now transitions to WalkMe. The final release (2503) and end of mainstream maintenance (30 Nov 2030, SAP Notes 3588576 and 52505) come from supplied notes and a partner article; confirm against SAP Notes.
- Sanskrit shlokas, quotes and benchmark names.

## Verify before print
- SAP Enable Now 2503 as final release and mainstream maintenance to 30 Nov 2030 come from the author's notes and a partner article; confirm in SAP Notes 3588576 and 52505.
- The two-Producer-installs-per-500-users rule and the default Imported/Learner behaviour come from older (1902/1908) documentation; confirm for your version.
- Gartner Market Guide for Digital Adoption Platforms: latest seen dated 31 Aug 2026; check for a newer edition.
- Quotes and shlokas carried over from the master; verify before print.
- The .docx and .pptx in this folder are the older edition and are not updated.
