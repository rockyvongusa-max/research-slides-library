# Months 11–12: Research Proposal & Final Project — Slide Package

This package contains a polished HTML slide deck built from the lesson plan in `months-11-12-lesson.md`. It is designed for immediate use — open `index.html` in any modern web browser to view the presentation.

## Files

- `index.html` — Self-contained reveal.js presentation (all CSS and JS loaded from CDN)
- `README.md` — This file

## How to View

### Option A: Open Directly (Simplest)
1. Navigate to this folder: `1-year-research-syllabus/deck-draft/months-11-12-slides/`
2. Double-click `index.html`
3. The presentation opens in your default browser

### Option B: Serve Locally (All Features)
If some features don't load when opening the file directly, run a local server:

```bash
# Python 3
python3 -m http.server 8000

# Then open: http://localhost:8000/
```

### Option C: View as Markdown Slides
The underlying content can also be rendered as Markdown slides using tools like:
- MarpCLI (`marp index.md`)
- Obsidian / VS Code slide previews
- Pandoc (`pandoc index.md -t revealjs -s -o index.html`)

*(Note: A raw Markdown conversion is not included here — use the HTML deck as the primary artifact.)*

## Presentation Overview

| Section | Slides | Content |
|---------|--------|---------|
| Title & Overview | 2 | Title slide + learning objectives |
| Course Map | 1 | Week-by-week schedule |
| Month 11: Planning | 10 | Topic funnel, feasibility, proposal structure, timeline, peer review |
| Month 12: Presentation | 8 | Citations, 1–2–3 rule, visual aids, rehearsal, celebration |
| Assessment | 2 | Summative weights + rubric |
| Quick Reference | 1 | Crash sheet for students |
| Teaching Tips | 1 | 10 key strategies |
| Resources | 1 | Link suggestions for teachers |

> **Total: ~25 slides** | **Estimated runtime: 45–60 minutes** (delivery pace)

## Customization Tips

- **Change colors:** Edit the CSS variables under `reveal h2`, `reveal h3`, and the color classes (`.orange`, `.yellow`, etc.)
- **Change theme:** Swap the `night.min.css` theme link for `white`, `league`, `beige`, or others from [reveal.js themes](https://revealjs.com/theming/)
- **Add presenter notes:** Each slide already has structured content — add Reveal's `data-markdown` or speaker notes blocks as needed
- **Print / PDF:** Use the browser's print dialog with "Save as PDF," or use `decktape` for a faithful reveal.js export

## Source Material

Source: `C:/Users/DARA-PC/Desktop/1-year-research-syllabus/deck-draft/months-11-12-lesson.md`

## License

Internal course material. Do not distribute without permission.
