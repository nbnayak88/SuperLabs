# Book 05: Build Workbook (SLA-20B-05)
Implementation Intelligence Lab. Edition 1H.2027, revised every 6 months. Reader: consultant, configurator, developer.

Worked example: a SAP Enable Now implementation (Manager, Producer, Instant Producer, SAP Companion) across the SAP Activate phases Discover to Deploy. 53 labs in 6 units (Unit 5 covers all 11 GICS sectors), 440 pages. Each lab has set-up, record-as-you-build, build steps, a configuration table, a paper simulation, a practice exercise with answer, a role plan and fillable entry sheets with review log and sign-off.

Not repeated from Book 04 (Runbook): running the product (roles in operation, incidents, monitoring, upgrades). This book stops at handover.

**"Do You Know?" trivia (Dec 2026):** every lab ends with one verified fact and prints its source. The facts are in `spec.json` under each lab's `trivia` key. The shared builder does not print that key yet, so a plain rebuild leaves the boxes out.

Files: the PDF is kept outside the repo (too large). `index.html` + `assets/` (online edition), `spec.json`. The Excel workbook and fillable HTML are not produced in this edition.

## Verify before print
- SAP states Enable Now transitions to WalkMe; confirm editions and dates in SAP Notes 3588576 and 52505.
- Menu names, sizing rules (Master Guide, older versions), the KBA 3554665 SCIM steps and Companion supported applications: confirm for your version.
- Configuration tables ask the learner to record values; no default values are asserted beyond the cited guides.
- Practice organisations, groups and data are invented.
- Quotes and shlokas carried over from the master; verify before print.
- Builder change: `admin_h`, `ops_h`, `exec_h` lab keys now override the lab section headings (defaults unchanged).
