# Months 3–4: Reading Research & Qualitative Methods — Slide Deck

This directory contains presentation materials for the **Months 3–4 Reading Research & Qualitative Methods** course (Weeks 9–16).

## Files

| File | Format | Notes |
|------|--------|-------|
| [`index.html`](index.html) | Reveal.js (self-contained HTML) | Open in a browser — no build step needed |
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

### Option 3 — Convert to another format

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

1. Title: Months 3–4 Reading Research & Qualitative Methods
2. Learning Objectives
3. Course Map: Weeks at a Glance
4. **Month 3** — Reading Research Effectively
5. Week 9 — The Art of Reading Abstracts (definitions + 4 mini-questions)
6. Week 9 — Abstract Autopsy Lab + 60-Second Scan + Homework
7. Week 10 — Paraphrasing & Avoiding Plagiarism (definitions + side-by-side)
8. Week 10 — Paraphrase Pair-Share + Paraphrase Ladder + Homework
9. Week 11 — Writing a Great Article Summary (template + activity)
10. Week 11 — Summary Speed Round + Full Article Summary Exercise
11. Month 3 Assessment & Grading Guidance
12. **Month 4** — Qualitative Methods (Transition)
13. Week 13 — Intro to Qualitative Methods (definitions + qual vs quant)
14. Week 13 — Method Match-Up + My Qualitative Question + Homework
15. Week 14 — Interviewing Skills (definitions + types of questions)
16. Week 14 — Question Quality Check + Build Your Interview Script + Homework
17. Week 15 — Observation & Field Notes (definitions + good vs bad notes)
18. Week 15 — Silent Observation Lab + Observation Plan + Homework
19. Week 16 — Coding Qualitative Responses (definitions + step-by-step)
20. Week 16 — Theme Sort Activity + Code Your Own Data
21. Month 4 Final Assignment — Interview Script & Short Results Write-Up
22. Assessment & Grading Guidance (formative + summative + rubric)
23. Teaching Tips Summary (Months 3–4)
24. Quick-Reference Handout (Research Reading Cheat Sheet)
25. End-of-Milestone Reflection + Closing

## License

Course content derived from the lesson plan `months-3-4-lesson.md` in the same `deck-draft` folder.
