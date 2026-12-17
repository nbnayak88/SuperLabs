# One builder, twenty specs

Decision: do not make 20 skills (one per book). Use one shared book builder (`builder/`, a patched copy of the `/sla-doc` template) plus one `spec.json` per book (`book-NN-name/spec.json`).

Why: the 20 books share design, front matter (tagline, Founder's letter, how-to-maximize page, personal page), quotes, shlokas, daily practice and the 1H/2H edition label. Only content differs. A fix to the design is then made once and every book gets it. Each book keeps its own index file in `books/`.

Per-book standard: 6 units, at most 32 labs, Industry lens = all 11 GICS sectors in sequence, product-agnostic with SAP as the worked example, Tour/Day/Week marked coming soon.
