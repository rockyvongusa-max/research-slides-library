# Months 9–10: AI in Research & Case Study Analysis — Slide Deck

## 📂 Package Contents

| Path | Description |
|------|-------------|
| `index.html` | Self-contained reveal.js presentation (19 KB) |
| `README.md` | This file — usage notes and source reference |

## 🚀 How to Open & View

### Easiest: just open the file
Double-click `index.html` in Windows Explorer. It uses CDN links, so no local install is required (you need an internet connection the first time).

### As a projector slideshow
```powershell
# Open in your default browser
Start-Process "C:\Users\DARA-PC\Desktop\1-year-research-syllabus\deck-draft\months-9-10-slides\index.html"

# Or launch in a specific browser
Start-Process "chrome" "C:\Users\DARA-PC\Desktop\1-year-research-syllabus\deck-draft\months-9-10-slides\index.html"
```

### Keyboard shortcuts
- `→` / `Space` — next slide
- `←` — previous slide
- `O` or `Esc` — slide overview
- `S` — presenter notes (blank in this deck)
- `F` — fullscreen
- `Home` — first slide

## 🧑‍🏫 Using in the Classroom

1. **Pre-class:** Review each slide and queue the teacher-tips in your own words — the slide text is distilled from the full lesson plan.
2. **During class:** Use the slide as visual scaffolding while you run activities (labs, detective exercises, critique circles).
3. **Post-class:** Send students a copy so they can review independently.

## 📝 Source Material

This deck is derived directly from
    
    C:/Users/DARA-PC/Desktop/1-year-research-syllabus/deck-draft/months-9-10-lesson.md

Key sections mapped to slides:

| Slides | Lesson Source |
|--------|---------------|
| "What Is AI?", "AI Exploration Lab", "Crash Sheet" | Week 33 + Appendix |
| "Strengths & Limits", "AI vs. Human" | Week 34 |
| "Bias in AI Outputs", "Bias Detective" | Week 35 |
| "Ethical Use", "Reflection Journal" | Week 36 |
| "Reading Research Reports", "Report Deconstruction" | Week 37 |
| "Methods & Findings", "Method Detective" | Week 38 |
| "Group Discussion & Critique", "Critique Circle" | Week 39 |
| "Wrap-Up", "Final Critique", "Assessment", "Crash Sheet" | Week 40 + Assessment guidance |

## 🎨 Design Notes

- **Two-color system:** Purple (Month 9 · AI) and blue (Month 10 · case studies) so listeners can visually track which phase is being discussed.
- **Cards & pills:** Used for activities, key terms, and rules — easier to scan than plain bullets.
- **Tables:** Kept minimal so they remain readable on projectors.
- **Reveal.js CDN:** Slides pull reveal.js from jsdelivr at render time; no npm/node install needed.

## ✅ What's Covered

- [x] 20+ structured slides covering all 8 weeks (33–40)
- [x] Every core concept from the lesson plan (AI basics, bias, ethics, research report anatomy, qualitative vs. quantitative, critique structure)
- [x] Every mini-activity summarized visually (exploration lab, bias detective, method detective, critique circle)
- [x] Assessment summary slide
- [x] Student "Crash Sheet" slide for quick review
- [x] Self-contained — no local dependencies needed beyond a browser and internet

## 🔧 Customization Tips

To change the color theme, edit the CSS variables in `<style>`:
```css
:root {
  --purple: #7c3aed;   /* Month 9 accent */
  --blue:   #2563eb;   /* Month 10 accent */
}
```

To adjust slide size for a projector, change the `width` / `height` in the `Reveal.initialize` call at the bottom of the file.

To print handouts (black & white), use your browser's print dialog with the deck open:
- Print → Save as PDF → set layout to Landscape

---

*Generated: 2026-06-04 | Source: `months-9-10-lesson.md` | Deliverable location: `months-9-10-slides/`*
