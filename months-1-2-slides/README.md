# Months 1–2: Research Foundations — Slide Deck

This directory contains presentation materials for the **Months 1–2 Research Foundations** course (Weeks 1–8).

## Files

| File | Format | Notes |
|------|--------|-------|
| [`index.html`](index.html) | Reveal.js (self-contained HTML) | Open in a browser — no build step needed |
| [`presentation.md`](presentation.md) | Markdown slides | Compatible with Marp, Slidev, or Pandoc |
| [`README.md`](README.md) | This file | — |

## How to Use

### Option 1 — Open the HTML directly (easiest)

1. Double-click **`index.html`** (or open it in any modern browser)
2. Use **arrow keys** to navigate, **F** for fullscreen, **S** for speaker notes
3. The deck loads Reveal.js from a CDN — no installation required

> Requires an internet connection on first load for the Reveal.js CDN assets.

### Option 2 — Serve locally (recommended for presentations)

```bash
# From this directory, start a simple HTTP server:
python3 -m http.server 8000
# or:  npx serve .

# Then open http://localhost:8000
```

### Option 3 — Convert the Markdown to another format

```bash
# Marp CLI → PDF
npx @marp-team/marp-cli presentation.md -o slides.pdf

# Marp CLI → HTML (standalone)
npx @marp-team/marp-cli presentation.md --html -o slides-standalone.html

# Pandoc → reveal.js HTML
pandoc presentation.md -t revealjs -s -o slides-pandoc.html

# Pandoc → PDF (requires a LaTeX engine)
pandoc presentation.md -t beamer -o slides.pdf
```

## Slide Structure (25 slides)

1. Title: Months 1–2 Research Foundations
2. Learning Objectives
3. Course Map: Weeks at a Glance
4. **Month 1** — What Is Research?
5. Week 1 — What Counts as Research? (definitions + examples)
6. Week 1 — Research Autobiography (homework)
7. Week 2 — Questions, Hypotheses & Evidence
8. Week 2 — Question Sort & Build a Hypothesis
9. Week 3 — What Makes a Great Research Question?
10. Week 3 — Question Speed-Dating & Workshop
11. Week 4 — Topic Mind Mapping & Connecting Ideas
12. Week 4 — My Topic Mind Map & Month 1 Deliverable
13. **Month 2** — Finding Good Sources
14. Week 5 — Primary vs. Secondary vs. Tertiary Sources
15. Week 5 — Sort & Log Practice
16. Week 6 — Reliable Websites & Journals
17. Week 6 — The 6-Point Website Credibility Checklist
18. Week 7 — Bias & Trustworthiness
19. Week 7 — Bias Bingo & Bias Audit
20. Week 8 — Mid-Milestone Assessment (Fact-Check + Anno Bib)
21. Final Deliverable Checklist & Grading Summary
22. Quick-Reference Cheat Sheet
23. Teaching Tips Summary
24. End-of-Milestone Reflection
25. Closing slide

## License

Course content derived from the lesson plan `months-1-2-lesson.md` in the same `deck-draft` folder.
