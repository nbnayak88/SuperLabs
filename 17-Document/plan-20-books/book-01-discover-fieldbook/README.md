# Book 01: Discover Fieldbook (1H.2027, design for review)

Tagline: Discover. Understand. Envision.

| File | What it is |
|---|---|
| `index.html` + `assets/` | Online digital edition (embeddable; quotes and shlokas rotate daily) |
| `Discover-Fieldbook-1H.2027.pdf` | A4 print edition (45 pages, 32 labs) |
| `spec.json` | The book's content (the only file that differs between books) |
| `founder.png` | Founder photo used on the letter page |

Unit 5 (Industry lens) covers all 11 GICS sectors in sequence: Energy, Materials, Industrials, Consumer Discretionary, Consumer Staples, Health Care, Financials, Information Technology, Communication Services, Utilities, Real Estate.
Total labs are capped at 32 per book.

Status: Tour, Day and Week editions are coming soon, to be built one by one.

## Rebuild
```
python3 ../builder/scripts/build.py spec.json out
```
Needs Python with Playwright and Chromium. The Sanskrit shlokas in `builder/scripts/qs.py` were written from memory and must be verified before print.
