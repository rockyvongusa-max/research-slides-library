# Months 7–8: Research Sequencing & Web Documentation — Slides

**Source lesson:** `../months-7-8-lesson.md`  
**Deliverable:** `index.html` (Reveal.js presentation, ~32 KB)  
**Format:** HTML slides — open `index.html` in any modern browser, no build step required.  
**Also viewable via:** GitHub Pages, Netlify Drop, or any static web host.

---

## What's in this package

This presentation covers all of Weeks 25–32 and both Months 7 and 8 of the Research Skills Program:

| Topic | Slides |
|-------|--------|
| What is an algorithm? (Week 25) | ✅ |
| Flowcharts — 5 shapes, universal language (Week 26) | ✅ |
| Pseudocode — rules, template, real example (Week 26) | ✅ |
| Debug a broken research procedure (Weeks 26 & 29) | ✅ |
| HTML basics — 5 essential tags + full skeleton (Week 27) | ✅ |
| Tag Detective activity — 8 intentional errors (Week 27) | ✅ |
| Navigation — links, anchors, navigation bars (Week 28) | ✅ |
| Publishing — hosting options & checklist (Week 28) | ✅ |
| Research page drafting & peer review (Week 30) | ✅ |
| Connecting pages & site maps (Week 31) | ✅ |
| Month 8 wrap-up — final assignment (Week 32) | ✅ |
| Assessment guidance — rubric & weights (end of module) | ✅ |
| Quick-reference crash sheet (student handout) | ✅ |
| End-of-module reflection questions (student) | ✅ |
| Suggested teacher resources | ✅ |

---

## How to view

**Option 1 — Open directly (fastest):**
1. Double-click `index.html` in File Explorer — it opens in your default browser.
2. Use arrow keys / swipe to navigate. Press `F` for fullscreen, `O` for overview.

**Option 2 — Serve locally (avoids CORS issues if you add images):**
```bash
# From the months-7-8-slides/ directory:
python3 -m http.server 8080
# Then open http://localhost:8080 in your browser.
```

**Option 3 — Deploy to a free host:**
- **Netlify Drop:** drag the entire `months-7-8-slides/` folder onto https://app.netlify.com/drop
- **GitHub Pages:** push the folder to a repo and enable Pages in Settings
- **Neocities:** create a site and upload the files

---

## How the slides are structured

- **Slide 1–2:** Title and learning-objectives overview
- **Slide 3:** Course map table (8 weeks at a glance)
- **Slide 4–7:** Month 7 content (Week 25–26 hands-on)
- **Slide 8:** Month 7 assessment summary
- **Slide 9–13:** Month 8 content (Week 27–32 hands-on)
- **Slide 14–16:** Final assignment, assessment rubric, teaching tips
- **Slide 17:** Student quick-reference crash sheet (printable-ish)
- **Slide 18:** Student end-of-module reflection prompts
- **Slide 19:** Teacher resource links
- **Slide 20:** Closing slide with motivational framing

Each slide is self-contained; can be printed or shared individually.

---

## How the lesson was converted

The Markdown lesson plan was structured around 8 weekly breakdowns, key terms tables, code snippets, and activities. The slides translate this into a teacher-ready deck by:

1. **Grouping by theme** rather than following the week-by-week format exactly (8 weeks → fewer, larger thematic slides)
2. **Preserving all code examples** — pseudocode, HTML skeleton, broken HTML snippet — in syntax-highlighted blocks
3. **Condensing key-terms tables** while keeping all original definitions intact
4. **Retaining all activity instructions** and teacher notes (teaching tips live as side comments on each slide)
5. **Adding a standalone crash sheet slide** so students can screenshot/print the vocabulary
6. **Including the full assessment rubric** as a table slide
7. **Wrapping up with reflection questions and a resource list** so the deck is a complete standalone handout

---

## Customising the deck

- **Theme:** Change `id="theme"` in `<head>` to any of the Reveal.js built-in themes:
  `black`, `white`, `league`, `sky`, `beige`, `simple`, `serif`, `solarized`, `blood`, `night`
- **Transitions:** Edit `transition:` in `Reveal.initialize()` — options: `none`, `fade`, `slide`, `convex`, `concave`, `zoom`
- **Adding images:** Drop PNG/JPG files into this folder, then add `<img src="your-image.png" alt="description">` inside any slide's `<section>`
- **Changing colours:** Edit the CSS in the `<style>` block (search for `#2563eb`, `#7c3aed`, etc.)
- **Size / aspect ratio:** Adjust `width: 1200` and `height: 700` in `Reveal.initialize()`
- **Slide numbering:** Edit `slideNumber:` value — set to `'c'` for cumulative, or `false` to hide

---

## Reveal.js version

Pinned to **Reveal.js 4.6.0** (loaded from cdn.jsdelivr.net) with the **monokai** syntax-highlighting theme.

- Reveal.js docs: https://revealjs.com
- Themes gallery: https://revealjs.com/themes/

---

## License / attribution

Lesson content © 2026–06–04 · Months 7–8 of 12 · Preceded by: Months 5–6 lesson completed.  
Presentation package created as a companion deliverable for the 1-year Research Skills Program.
