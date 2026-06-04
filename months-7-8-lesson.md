# Months 7–8: Research Sequencing & Web Documentation — Lesson Plan

**Course Span:** Weeks 25–32 of the Research Skills Program
**Audience:** Absolute beginners, no prior research or coding experience required
**Format:** Guided lesson plan with weekly breakdowns, activities, exercises, and assessment guidance
**Purpose:** Bridge the gap between "doing research" and "sharing research." In Month 7, students learn to break research processes into clear, repeatable steps using algorithms, pseudocode, and flowcharts — turning messy real-world problems into logical sequences. In Month 8, they bring those skills online by learning basic HTML and building a simple, published research webpage that documents a topic they have explored. By the end, students will have created something real, shareable, and technically grounded.

---

## 🎯 Overall Learning Objectives

By the end of Weeks 25–32, students will be able to:

- Explain what an algorithm is in plain language and everyday terms
- Break a simple research task into numbered, ordered steps
- Read and create basic flowcharts using standard symbols
- Write clear pseudocode for a research process
- Identify logical errors (missing steps, wrong order, infinite loops) in a procedure
- Understand the basic structure of an HTML document
- Create a simple, well-structured research webpage with headings, paragraphs, and links
- Use navigation elements to connect multiple pages or sections
- Publish a basic webpage to a free hosting platform or local file
- Reflect on how research structure and web structure are both about organization and clarity

---

## 🗺️ Course Map: Weeks at a Glance

| Week | focus | Key Activity |
|------|-------|--------------|
| 25 | What Is an Algorithm? | Algorithm deconstruction lab |
| 26 | Flowcharts & Pseudocode | Research process flowchart & pseudocode report |
| 27 | HTML Basics & Research Pages | Build-a-page lab |
| 28 | Navigation, Headings & Publishing | Publish your topic page |
| 29 | Month 7 Mid-Point Review | Debug a broken procedure |
| 30 | Research Page Drafting | Draft and peer review |
| 31 | Connecting Pages & Navigation | Navigation-building studio |
| 32 | Month 8 Wrap-Up | Published webpage + reflection due |

---

---

# 🟣 MONTH 7 — Algorithms as Research Steps

## Week 25: What Is an Algorithm?

### Teaching Tips (Start Here!)
- **An algorithm is just a recipe.** Every student has followed a recipe or a set of instructions. Remind them: "If you can make toast, you already understand algorithms."
- **Emphasize that order matters.** Ask: "What happens if you put your socks on after your shoes? What happens if you analyze data before you collect it?" This builds intuition for sequencing.
- **Use real research examples.** Show how a real research process — like "collect survey → clean data → make charts → write findings" — is itself an algorithm.
- **Keep it concrete.** Avoid computer-science jargon. Use words like "steps," "order," "decision point," and "repeat" instead of "iteration," "branching," and "conditional logic" at first.

---

### 🧠 Definitions & Key Terms

| Term | Plain-English Definition | Example |
|------|--------------------------|---------|
| **Algorithm** | A step-by-step set of instructions for solving a problem or completing a task | A recipe for chocolate chip cookies; the steps for conducting a survey |
| **Step** | One individual action in a sequence | "Step 1: Write down your research question" |
| **Sequence** | The order in which steps happen | Collect data → clean data → analyze data (wrong order breaks the process) |
| **Input** | Information or materials you start with | Survey responses, raw data, a research question |
| **Output** | The result or product you get at the end | A cleaned dataset, a bar chart, a written summary |
| **Decision point** | A place where the process branches based on a condition | "If response is blank → ask again; If not → move to next question" |
| **Condition** | A test or question with a yes/no or true/false answer | "Is the response blank?" "Is the number over 100?" |
| **Loop / repeat** | Doing the same step more than one time | Asking 20 people the same survey question |
| **Error / bug** | A mistake in the steps that causes the wrong output (or no output) | Forgetting to save data, so all work is lost |
| **Pseudocode** | "Fake code" — plain-English instructions that look like code but anyone can read | "FOR each student in class: ask question, write down answer" |

---

### 🔍 Algorithms Are Everywhere (Brainstorm List)

Ask students: "What algorithms do you follow every day without thinking about it?" Write responses on the board. Typical answers might include:

- Morning routine (brush teeth → get dressed → eat breakfast)
- Making a sandwich (bread → spread → filling → bread)
- Logging into a computer (enter password → press enter → wait for desktop)
- Charging a phone (plug in → wait → unplug at 100%)
- Google searching (type words → press enter → click a result)

**Key insight to draw out:** Every one of these can be written as numbered steps. Every one has a correct order. Every one can go wrong if you skip or rearrange a step.

---

### ✏️ Mini Activity: Algorithm Deconstruction (20 min)

**Setup:** Write three everyday tasks on the board:
1. Making a cup of tea or coffee
2. Getting dressed for school
3. Buying a snack from the cafeteria

**Instructions:**
1. Students work in pairs. Each pair picks one task.
2. Write the task as a numbered sequence of at least 8 steps.
3. Swap with another pair. The other pair follows the steps literally — even if the steps are silly or missing something.
4. Discuss: What went wrong? Did anyone forget a step? Did order matter?

**Expected discoveries:**
- You cannot pour water before putting the cup in place.
- "Get dressed" is too vague — which clothing first?
- "Buy a snack" requires money, a trip to the cafeteria, and a choice.

---

### 📝 Guided Exercise: Write the "Research Survey" Algorithm

**Task:** Write a clear, numbered algorithm for conducting the survey you designed in Month 5.

**Template:**

```markdown
ALGORITHM: How to Conduct My Survey
====================================

INPUTS:
- Survey questions (printed or digital)
- List of respondents
- Pen / device to record answers
- Clipboard or survey app

STEP-BY-STEP PROCESS:

1. ________________________________________________________
2. ________________________________________________________
3. ________________________________________________________
4. ________________________________________________________
5. ________________________________________________________
6. ________________________________________________________
7. ________________________________________________________
8. ________________________________________________________

OUTPUT:
- Completed survey responses
- (Optional) Basic tally of answers

WHAT COULD GO WRONG?
- ________________________________________________________
- ________________________________________________________

HOW WOULD YOU FIX IT?
- ________________________________________________________
```

**Example (for reference after students attempt their own):**

```markdown
1. Print 20 copies of the survey.
2. Approach first classmate during break time.
3. Explain the survey and ask if they want to participate.
4. If yes → hand them the survey and clipboard.
5. Wait for them to finish, then collect the response.
6. Say thank you and move to next person.
7. Repeat Steps 2–6 until 20 responses are collected.
8. Check that all surveys are filled out before leaving.
```

---

### 🏠 Week 25 Homework
- **Task:** Write a 10-step algorithm for a household chore or school task (cleaning your room, packing your bag, making breakfast, etc.). Test your algorithm on a sibling or friend — did they succeed? If not, revise one step and explain why.
- **Due:** Start of Week 26

---

## Week 26: Flowcharts & Pseudocode

### Teaching Tips
- **Flowcharts use a universal language.** The same shapes are used around the world. Once students learn five shapes, they can read any flowchart.
- **Pseudocode bridges the gap.** It is easier than real programming but structured enough to catch logical errors. Frame it as "organized thinking."
- **Start with pen and paper.** Don't open a computer yet. Flowcharts are visual. Drawing them by hand helps students understand the logic before they translate it.
- **Celebrate "bad" flowcharts.** Show examples of confusing or incorrect flowcharts and ask students to fix them. Normalize making mistakes in logic.

---

### 🧠 Definitions & Key Terms

| Term | Plain-English Definition | Example |
|------|--------------------------|---------|
| **Flowchart** | A diagram that shows the steps of a process using standard shapes and arrows | A flowchart showing how to decide whether to include an outlier in your data |
| **Oval** | Start/end symbol in a flowchart | "Start: Survey Monkey" → oval |
| **Rectangle** | A process step — doing something | "Write question" or "Enter data in spreadsheet" |
| **Diamond** | A decision point with yes/no branches | "Is the response blank?" |
| **Parallelogram** | Input or output — getting or giving information | "Read survey response" or "Print chart" |
| **Arrow / connector** | Shows the direction of flow from one step to the next | Arrow pointing from "Ask question" to "Write answer" |
| **Pseudocode** | Plain-English instructions written in a semi-structured format that resembles code | `IF response is blank THEN ask again` |
| **Loop** | A repeating sequence of steps | "FOR each of 20 classmates: give survey, collect response" |
| **Branch** | A path that splits when a condition is met | `IF answer is A → Category 1; ELSE → Category 2` |
| **Debug** | To find and fix errors in a process or set of steps | "I forgot Step 4: save the file. Fixed." |

---

### 🔍 Flowchart Symbols at a Glance

```
┌─────────────┐
│    START    │  ← Oval (beginning or end)
└──────┬──────┘
       ▼
┌─────────────┐
│ Do something │  ← Rectangle (action step)
└──────┬──────┘
       ▼
   ┌───────┐
   │ Yes?  │  ← Diamond (decision: yes/no or true/false)
   └───┬───┘
       ▼
  Read result  ← Parallelogram (input / output)
       │
       ▼
┌─────────────┐
│     END     │  ← Oval
└─────────────┘
```

**Teacher tip:** Print this cheat sheet and keep it visible during the flowchart activity.

---

### ✏️ Mini Activity: Build a Flowchart (25 min)

**Task:** In pairs, create a flowchart for one of the following research processes:
1. Deciding whether to keep or remove a survey response
2. Conducting a 5-question interview
3. Creating a chart from survey data

**Requirements:**
- At least 5 shapes
- One decision diamond (yes/no branch)
- At least one input/output parallelogram
- Clear start and end ovals
- Arrows connecting every step

**Gallery walk:** Students post their flowcharts on the wall. Everyone walks around with sticky notes, leaving one "I like..." and one "I wonder..." comment per chart.

---

### 📝 Guided Exercise: Write Pseudocode

**What pseudocode is:** Pseudocode is like writing instructions for a very literal friend. You do not need to know any programming language. You just need to be clear, direct, and structured.

**Rules for writing pseudocode:**
1. Use simple, direct language (no fancy words)
2. Use uppercase or special formatting for keywords: `IF`, `THEN`, `ELSE`, `FOR EACH`, `REPEAT`, `END`
3. Indent steps that are inside a loop or condition
4. Be specific — "ask the question" is better than "do the interview"

**Template:**

```markdown
PSEUDOCODE: [Your Process Name]
====================================

START

SET [variable name] = [value]

FOR EACH [item in list]:
    DO [action]
    IF [condition]:
        THEN [action]
    ELSE:
        [action]
    END IF
END FOR

OUTPUT [result]

END
```

**Example: Survey process pseudocode**

```markdown
PSEUDOCODE: Conduct 20 Classmate Surveys
====================================

START

SET survey_topic = "Favorite Study Snack"
SET num_responses_needed = 20
SET num_collected = 0

REPEAT UNTIL num_collected = 20:
    APPROACH next classmate
    SAY: "Can I ask you 3 quick questions for a research project?"

    IF they say YES:
        ASK Question 1, record answer
        ASK Question 2, record answer
        ASK Question 3, record answer
        ADD 1 to num_collected
    ELSE:
        SAY: "No problem, thanks anyway!"
        CONTINUE (move to next person)
    END IF
END REPEAT

OUTPUT:
- Total responses collected: num_collected
- Raw data sheet with all answers

END
```

---

### 📝 Guided Exercise: Debug a Broken Procedure

**Scenario:** A student wrote this "algorithm" for analyzing survey data. What is wrong with it?

```markdown
1. Open the survey results.
2. Look at the data.
3. Make a chart.
4. Write the findings.
5. Done!
```

**Discussion questions:**
- What is missing? (cleaning, checking for errors, calculating statistics, labeling)
- What could go wrong if someone followed these steps exactly?
- Rewrite the algorithm with at least 3 new steps added in the right places.

**Expected fixes:**
- Add: "Clean the data first (fix typos, remove blanks, check for duplicates)."
- Add: "Calculate at least one percentage and one average before making the chart."
- Add: "Label the chart with a title, axis labels, and your name."

---

### 🏠 Week 26 Homework
- **Task:** Complete the **Pseudocode Report** assignment.
  - Choose one research process from Month 5 or Month 6 (survey, experiment, data cleaning, chart-making, or statistical summary)
  - Write its pseudocode using the template above
  - Draw a matching flowchart with at least 6 shapes
  - Write a 2-paragraph reflection: "Which step was hardest to write clearly? Why? How did drawing the flowchart help (or not help) your understanding?"
- **Due:** Start of Week 29 (Month 7 mid-point review)

---

---

# 🔵 MONTH 8 — Web Research Documentation

## Week 27: HTML Basics & Simple Research Pages

### Teaching Tips
- **HTML is just organized text.** Tell students: "A webpage is just a text file with some labels in it. If you have written an essay with headings, you already understand 80% of HTML."
- **Start with a text editor, not a fancy tool.** Use Notepad (Windows) or TextEdit (Mac). Students need to see that HTML is plain text — nothing magical.
- **Show the source of real websites.** Open a simple page, right-click → "View Page Source." Let students see the tags in action.
- **Emphasize nesting and closing tags.** Beginners commonly forget closing tags (`</p>`, `</h1>`, `</div>`). Use the sandwich analogy: every opening tag needs a matching closing tag, like bread around the filling.
- **Errors are forgiving.** If a tag is wrong, the browser just does its best. Remind students that getting one tag wrong is not a disaster — it is how everyone learns.

---

### 🧠 Definitions & Key Terms

| Term | Plain-English Definition | Example |
|------|--------------------------|---------|
| **HTML** | HyperText Markup Language — the code used to create webpages | `<h1>My Survey Results</h1>` |
| **Tag** | A label written in angle brackets `< >` that tells the browser what something is | `<p>` starts a paragraph, `</p>` ends it |
| **Element** | An opening tag + content + closing tag | `<h1>My Title</h1>` (the whole thing) |
| **Attribute** | Extra information inside an opening tag, like `href` for a link | `<a href="survey.html">See Survey</a>` |
| **Opening tag** | The start of an element, written with just `<tagname>` | `<p>` |
| **Closing tag** | The end of an element, written with `</tagname>` | `</p>` |
| **Nesting** | Putting one element inside another | `<p>This is <strong>important</strong> text.</p>` |
| **Heading** | A large title for a section of a page (`<h1>` is biggest, `<h6>` smallest) | `<h1>Survey Results</h1>` |
| **Paragraph** | A block of text, wrapped in `<p>` tags | `<p>50 students responded to my survey.</p>` |
| **Link / hyperlink** | A clickable connection to another page or website | `<a href="month5.html">Month 5 Survey</a>` |
| **Image** | A picture embedded on a page using the `<img>` tag | `<img src="chart.png" alt="Bar chart of snack preferences">` |
| **Attribute** | Extra information inside a tag, like `src` for image location | `src="chart.png"` tells the browser where to find the image |
| **Browser** | The program that reads HTML and shows you a webpage | Chrome, Firefox, Safari, Edge |
| **File extension** | The `.html` at the end of a filename tells the computer this is a webpage | `research.html`, not `research.txt` |

---

### 🔍 The Five HTML Tags Every Beginner Needs

| Tag | Purpose | Example | Result |
|-----|---------|---------|--------|
| `<html>` ... `</html>` | Wraps the whole page | `<html>` ... `</html>` | Tells browser: this is HTML |
| `<head>` ... `</head>` | Holds page information (title, metadata) | `<head><title>My Page</title></head>` | Shows in browser tab |
| `<body>` ... `</body>` | Holds everything visible on the page | `<body><h1>Hello</h1></body>` | Renders on screen |
| `<h1>` ... `</h1>` | Main page heading (largest) | `<h1>My Research</h1>` | Big bold title |
| `<h2>` ... `</h2>` | Sub-heading | `<h2>Survey Results</h2>` | Medium bold sub-title |
| `<p>` ... `</p>` | A paragraph of text | `<p>I surveyed 20 students.</p>` | Normal text block |
| `<a>` ... `</a>` | A link (with `href` attribute) | `<a href="page2.html">Next</a>` | Clickable link |
| `<img>` | An image (self-closing) | `<img src="photo.jpg" alt="Photo">` | Picture on page |

---

### ✏️ Mini Activity: Tag Detective (20 min)

**Preparation:** Prepare a short HTML file on the board or projector with **10 intentional mistakes** (missing closing tags, wrong nesting, misspelled tags, etc.).

**Example bad HTML:**

```html
<html>
<head>
<<title>My Research Pagetitle>
</head>
<body>
<h1Survey Results</h1>
<p>I asked 20 students about their favorite snacks.
<p>The results are shown below:
<img src="chart.jpg" alt="chart">
<a href="results.html">See Results</a>
</body>
</html>
```

**Mistakes to find (don't show these to students at first):**
1. Missing `</` before closing title tag
2. Misspelled title tag on opening (`<<title>`)
3. Misspelled title tag on closing (`title>` instead of `</title>`)
4. Missing `>` on opening `<h1>` tag
5. Missing `</p>` closing tag for first paragraph
6. Missing `</body>` tag (actually present, but could remove it)
7. Missing `alt` attribute value for image
8. Image path might be wrong if file doesn't exist

**Instructions:**
1. Students work in pairs to find all errors.
2. They rewrite the corrected version on paper or in a text editor.
3. Test their version by saving as `.html` and opening in a browser (teacher-guided).

---

### 📝 Guided Exercise: Build Your First Research Page

**Goal:** Create a single webpage that introduces your research topic from Month 5 or Month 6.

**Step-by-step instructions:**

1. Open a plain text editor (Notepad on Windows, TextEdit on Mac).
2. Type the following HTML skeleton:

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>My Research Topic</title>
</head>
<body>

<h1>My Research Topic: [Your Topic]</h1>

<h2>What I Wanted to Find Out</h2>
<p>I wanted to know _________________________________. 
So I created a survey asking _________________________________. 
My research question was: _________________________________. </p>

<h2>How I Collected Data</h2>
<p>I surveyed ________________ classmates during ________________. 
Each person answered ________________ questions. 
The survey asked about _________________________________. </p>

<h2>What I Found</h2>
<p>The most interesting result was _________________________________. 
_________________________________% of respondents said _________________________________. </p>

<h2>My Chart</h2>
<img src="your-chart-filename.png" alt="Chart showing my survey results">

<h2>One Thing I Learned</h2>
<p>_________________________________. </p>

</body>
</html>
```

3. Replace all the `_______________` blank spaces with your own content.
4. Save the file as `research.html` (make sure the file extension is `.html`, not `.txt`).
5. Double-click the file — it should open in your web browser.
6. If something looks wrong, check:
   - Did you close all your tags? (`</p>`, `</h2>`, etc.)
   - Did you miss any `>` symbols?
   - Did you save it as `.html`?

**Teacher tip:** Walk around while students type. The most common issues are:
- Saving as `.txt` instead of `.html`
- Missing closing tags
- Typing `<img>` without the `src` attribute or with a wrong path

---

### 🏠 Week 27 Homework
- **Task:** Complete your `research.html` page. Make sure it has at least 3 headings and 2 paragraphs. Add an image (a chart you created, a survey photo, or a custom drawing saved as PNG/JPG). Open it in your browser and make sure everything looks correct.
- **Due:** Start of Week 28

---

## Week 28: Navigation, Headings & Publishing

### Teaching Tips
- **Navigation is about kindness.** Tell students: "A webpage without navigation is like a building with no doors. If someone arrives, how do they get where they want to go?"
- **Anchor links are magic.** Students are amazed that `<a href="#section2">Go to Results</a>` linked to `<h2 id="section2">Results</h2>` can jump to a spot on the same page. Demo this live.
- **Publishing feels real.** Even publishing to a free service like Neocities, GitHub Pages, or Netlify Drop makes students feel like real web creators. If the school blocks external hosting, students can share their `.html` files via Google Drive or email — they are still "published" in a meaningful way.
- **Keep it simple.** Don't teach CSS, frameworks, or complex design yet. A clean, readable page with good headings and at least one link is a complete success for Month 8.

---

### 🧠 Definitions & Key Terms

| Term | Plain-English Definition | Example |
|------|--------------------------|---------|
| **Navigation link** | A clickable link that takes the user to another page or section | `<a href="survey.html">View Survey</a>` |
| **Anchor link / jump link** | A link that jumps to a specific section on the same page | `<a href="#results">Jump to Results</a>` |
| **`id` attribute** | A unique label for an element so you can link to it | `<h2 id="results">Results</h2>` |
| **`href` attribute** | "Hypertext reference" — tells the link where to go | `href="data.html"` or `href="https://..."` |
| **Home page** | The main page that loads first, usually named `index.html` | `index.html` |
| **Relative link** | A link to another file in the same folder | `href="page2.html"` |
| **Absolute link** | A link to a full website address | `href="https://www.google.com"` |
| **List** | An HTML list — ordered (`<ol>`) or unordered (`<ul>`) | `<ul><li>Item one</li></ul>` |
| **Nested page** | A second webpage linked from the first | `page2.html` linked from `index.html` |
| **Host** | A service that stores and serves your webpage online | Netlify, GitHub Pages, school web server |
| **URL** | The web address of a page | `https://mypage.neocities.org/research.html` |

---

### 🔍 Navigation Cheat Sheet

| Goal | HTML Code |
|------|-----------|
| Link to another page in same folder | `<a href="page2.html">Go to Page 2</a>` |
| Link to a section on same page | `<a href="#section-id">Jump to Section</a>` |
| Label a section so it can be linked to | `<h2 id="section-id">Section Title</h2>` |
| Link to an external website | `<a href="https://..." target="_blank">Site Name</a>` |
| Open link in new tab | Add `target="_blank"` inside the `<a>` tag |

---

### ✏️ Mini Activity: Navigation Building Studio (20 min)

**Goal:** Create a simple two-page research website.

**Setup:**
- Students already have `research.html` (their intro page) from Week 27.
- Now they will create `data.html` (a second page showing their raw data or a data table)

**Instructions:**
1. **On `research.html`:** Add two navigation links at the top:
   - "Home" (links back to `research.html` itself)
   - "See My Data" (links to `data.html`)

2. **Create `data.html`** with this skeleton:

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>My Research Data</title>
</head>
<body>

<h1>My Raw Data</h1>

<h2>Survey Question 1</h2>
<p>Question: _________________________________ </p>

<table border="1">
    <tr>
        <th>Response</th>
        <th>Count</th>
    </tr>
    <tr>
        <td>Answer A</td>
        <td>__</td>
    </tr>
    <tr>
        <td>Answer B</td>
        <td>__</td>
    </tr>
</table>

<h2>Survey Question 2</h2>
<p>Question: _________________________________ </p>

<!-- Add your table here -->

<p><a href="research.html">← Back to Home Page</a></p>

</body>
</html>
```

3. Add one link on `data.html` that returns to `research.html`.

4. Test both pages by double-clicking each file in the folder. Navigate between them using your links.

**Teacher tip:** The simplest navigation is: every page links back to the home page. This prevents students from getting "lost."

---

### 📝 Guided Exercise: Add Structure With Headings and Lists

**Task:** On `research.html`, add a `<ul>` (unordered list) under the "One Thing I Learned" section listing three new things you learned from your research.

**Example:**
```html
<h2>Three Things I Learned</h2>
<ul>
    <li>Most students prefer chocolate chip cookies over oatmeal raisin.</li>
    <li>60% of students study after school, which was higher than I expected.</li>
    <li>A lot of people skipped the GPA question — I should make it optional next time.</li>
</ul>
```

**Optional challenge:** Change the list to an ordered list `<ol>` if the items have a natural sequence.

---

### 🏠 Week 28 Homework
- **Task:** Add at least one more page or section to your website. You could add:
  - A second page showing your charts or raw data
  - A "Reflection" page with your Month 5–6 reflection
  - A "References" page listing sources you used in your research
- Make sure every page links back to the home page.
- **Due:** Start of Week 30

---

## Week 29: Month 7 Mid-Point Review

### Teaching Tips
- **Revisit the connection between algorithms and research.** Ask: "Where did you see an algorithm this week outside of class?" (Recipes, game instructions, app onboarding — all are algorithms.)
- **Celebrate pseudocode.** Many students feel proud when they realize they have already written something that looks like real programming logic.
- **Emphasize debugging as a skill, not a failure.** Debugging is a normal, expected part of every process. Remind students that even professional programmers spend a large portion of their time finding and fixing errors.

---

### ✏️ Mini Activity: Debug the Research Procedure (15 min)

Display a flawed research algorithm on the board. Students identify and fix the errors in small groups.

**Flawed Algorithm Example:**

```markdown
1. Write your research question.
2. Collect survey data.
3. Remove any responses you don't like.
4. Enter all data in a spreadsheet.
5. Make a bar chart.
6. Write your findings.
```

**Discussion:**
- What is wrong with Step 3? (Removing responses you "don't like" introduces bias.)
- Is Step 5 the best next step? Should you calculate stats first? (Yes — know your numbers before drawing.)
- What is missing? (A data-cleaning step, a check for missing values, a title/labels for the chart.)

**Revised version (class creates together):**

```markdown
1. Write your research question.
2. Design your survey.
3. Pilot-test with 2–3 classmates and revise.
4. Collect at least 15 responses.
5. Enter all responses in a spreadsheet.
6. Clean the data (fix typos, check duplicates, decide on blanks).
7. Calculate at least one percentage and one average.
8. Create a labeled chart.
9. Write findings with numbers, labels, and a conclusion.
```

---

### 📝 Guided Exercise: Flowchart Check-In

**Task:** Take the pseudocode report you wrote for Week 26. Swapping with a partner, each student:
1. Reads their partner's pseudocode out loud.
2. Their partner draws a flowchart based on what they hear.
3. Compare: did the flowchart match the pseudocode?
4. If not — where was the pseudocode unclear?

**Reflection question:** "Which was easier to write: the pseudocode or the flowchart? Why?"

---

### 🏠 Week 29 Homework
- **Task:** Finalize your pseudocode report. Ensure your flowchart has at least 6 shapes, one decision diamond, and one loop. Write a final 3-paragraph reflection on what you learned about organizing research steps.
- **Due:** Start of Week 30

---

---

# 🔷 MONTH 8 — Web Research Documentation (continued)

## Week 30: Research Page Drafting & Peer Review

### Teaching Tips
- **Peer review is powerful.** Students often spot a broken link or missing closing tag faster than the author does. Build in a structured peer review every week.
- **Content first, design second.** Remind students: "A plain page with good content is better than a beautiful page that says nothing."
- **Keep the browser open.** Encourage students to keep their `.html` file open in a browser alongside their text editor. Every time they save and refresh, they can see the result immediately.

---

### ✏️ Mini Activity: Peer Review Gallery (20 min)

**Instructions:**
1. Each student opens their `research.html` on their own screen.
2. Students circulate and visit 2 classmates' pages.
3. At each page, they must find:
   - At least one thing that works well (great title, clear writing, nice chart)
   - At least one thing to improve (a spelling error, a broken tag, a missing section)
4. Leave the feedback on sticky notes or in a shared document.

**Whole-class debrief:** Ask for highlights. "What is one impressive thing you saw on a classmate's page?"

---

### 📝 Guided Exercise: Add a References Section

**Task:** Research pages look more credible with a references section. Add one to your `research.html`.

```html
<h2>References</h2>
<ul>
    <li>Source 1: [title], [author/organization], [URL or book]</li>
    <li>Source 2: [title], [author/organization], [URL or book]</li>
    <li>Source 3: [title], [author/organization], [URL or book]</li>
</ul>
```

**Teacher tip:** This is a natural bridge to Month 12's citation lessons. Remind students that crediting sources matters both on webpages and in research papers.

---

### 🏠 Week 30 Homework
- **Task:** Revise `research.html` based on peer feedback. Add a references section, fix any broken tags, and make sure every section has a heading. Ensure your page has at least 3 headings, 4 paragraphs, 1 image, 1 list of at least 3 items, and 1 link.
- **Due:** Start of Week 31

---

## Week 31: Connecting Pages & Navigation Polish

### Teaching Tips
- **Three-page minimum is the magic number.** Two pages feel like an accident. Three pages feel like a website. Encourage every student to hit at least three connected pages.
- **A good homepage acts as a table of contents.** Model how a simple `<ul>` list of links at the top of `index.html` helps visitors find their way.
- **Test on another device if possible.** If a school computer lab is available, have students open each other's sites on different machines to catch path issues.

---

### ✏️ Mini Activity: Site Map Sketch (15 min)

**Task:** On paper, draw a site map for your research website.
- Draw a box for every page.
- Draw arrows showing how the pages link to each other.
- Every page must link back to the homepage.

**Example site map:**

```
         [ Home page ]
             /   \
            /     \
     [ Data Page ] [ Reflection Page ]
```

**Discussion:** Ask a few students to share. Which site map was the simplest? Which was the most interesting to navigate?

---

### 📝 Guided Exercise: Add a Navigation Bar

**Task:** Add a simple navigation bar to the top of every HTML page in your site.

```html
<hr>
<p>
    <a href="index.html">Home</a> |
    <a href="data.html">My Data</a> |
    <a href="reflection.html">Reflection</a> |
    <a href="references.html">References</a>
</p>
<hr>
```

**Instructions:**
1. Copy this navigation block to the top of every page in your site.
2. Adjust the links so each page uses the correct filenames.
3. Test that every link works by clicking through.
4. Add a "← Back to Home" link at the bottom of every non-home page.

**Optional:** If students want a challenge, use anchor links to jump to sections *within* the same page:

```html
<!-- In the navigation bar: -->
<a href="#findings">Findings</a> | 
<a href="#data">Data</a>

<!-- In the page body: -->
<h2 id="findings">Findings</h2>
...
<h2 id="data">My Data</h2>
```

---

### 🏠 Week 31 Homework
- **Task:** Finalize your website with at least 3 pages (Home, Data, and one more). Every page must have:
  - The same navigation bar at the top
  - A link back to the home page at the bottom
  - No broken links (test every link!)
  - Valid HTML (all tags closed, no obvious typos)
- **Due:** Start of Week 32

---

## Week 32: Month 8 Wrap-Up — Publish & Reflect

### Teaching Tips
- **Publishing is a milestone.** Whether students publish to a free web host or share a local `.html` file, take a moment to acknowledge that they have built something real and viewable.
- **Reflection deepens learning.** End with a structured reflection so students connect web skills back to research skills.
- **Document the URL or file.** If using a host, have students record their live URL. If sharing files, have them name and organize their folder properly.
- **Look forward.** Remind students: "Your pagemaking skills are the foundation for the final project in Month 11, when you will create a full research portfolio."

---

### ✏️ Mini Activity: Site Tour (15 min)

Each student has 2 minutes to present their website to the class:
- What is their research topic?
- How many pages do they have?
- What is one thing they are proud of on their site?
- What was the hardest part?

**Optional:** If publishing online, have students share their live URLs. Others visit and leave verbal feedback.

---

### 📝 Month 8 Final Assignment

#### Part A: Research Website (3+ pages)
- **Home page** (`index.html`): Introduces your research topic, question, and a summary of findings
- **Data page** (`data.html`): Shows your raw data table or at least one chart
- **Reflection or References page**: One page with either a reflection on your research process OR a list of references/sources

**Every page must include:**
- A heading (`<h1>` or `<h2>`) identifying the page
- At least 2 paragraphs of real content (no placeholder text)
- The shared navigation bar
- A link back to the home page

#### Part B: HTML Structure Check
- Save a screenshot of your text editor showing each HTML file's code.
- Write 3 sentences explaining how you structured your `<head>` and `<body>` tags.

#### Part C: One-Minute Reflection
On a separate document, answer:
1. How is writing HTML similar to writing a research paper outline?
2. What is one HTML tag you found useful and why?
3. What would you add to your website if you had more time?

---

## 📊 Month 7–8 Assessment Guidance

### Formative (Weeks 25–28)

| Tool | Purpose |
|------|---------|
| Algorithm deconstruction lab | Check understanding of sequencing and order |
| Flowchart creation | Assess ability to visualize process logic |
| Pseudocode report review | Verify structured thinking and step clarity |
| Tag detective activity | Verify HTML tag recognition and syntax |
| Build-a-page lab | Assess basic webpage construction skills |
| Peer review of research.html | Provide feedback on content and structure |
| Navigation building studio | Check understanding of links and multi-page sites |

### Summative (end of Months 7–8)

| Assignment | Weight | What to Look For |
|-----------|--------|-----------------|
| Pseudocode Report (Month 7) | 30% | Clear steps, use of conditional/loop language, flowchart matching, reflection on challenges |
| Research Website Draft | 25% | Valid HTML structure, at least 3 pages, working navigation, real content, image included |
| Data Page & Chart | 20% | Shows actual research data from Months 5–6, chart or table properly labeled |
| Peer Review Participation | 10% | Quality of feedback given, ability to identify good and weak elements in classmates' work |
| Final Reflection | 15% | Thoughtful connection between algorithmic thinking, research structure, and web organization |

---

### Simple Grading Rubric Snippet: Research Website

| Criteria | Excellent (4) | Good (3) | Needs Work (2) | Incomplete (1) |
|----------|---------------|---------|----------------|----------------|
| **HTML validity** | All tags properly closed; no syntax errors | 1–2 minor tag errors | Multiple tag errors | Broken or non-functional page |
| **Navigation** | Every page links to every other page; home page linked back to throughout | All pages link home; minor missing cross-links | Some pages cannot reach home | No navigation links |
| **Content depth** | All pages have meaningful, original content tied to research | Most pages have real content; 1 page is thin | Some pages use placeholder or very brief text | Multiple pages empty or placeholder only |
| **Structure & headings** | Clear hierarchy: h1 title, h2 section heads, logical flow | Headings present but hierarchy slightly messy | Headings minimal or repetitive | No heading structure |
| **Chart or data page** | Data page includes real data, labeled chart/table, or both | Data present but chart or table lacks labels | Data minimal or unlabeled | Data page missing entirely |
| **Writing quality** | Text is clear, proofread, and well-organized | Minor spelling/grammar errors | Frequent errors but message clear | Very unclear or unreadable |

---

---

## 💡 Teaching Tips: Months 7–8 Summary

1. **Normalize confusion.** HTML and algorithms feel foreign at first. Tell students: "This feels weird now, but in two weeks it will feel normal. That is what learning looks like."
2. **Use analogies.** HTML = essay structure. Algorithm = recipe. Flowchart = map. Every abstract concept has a concrete parallel students already know.
3. **Visuals first, code second.** Always draw or show a flowchart/image before opening the text editor. Visual thinking leads to better code.
4. **Celebrate broken code.** When something does not work, say: "Great — now we get to debug!" Normalize the troubleshooting process.
5. **Connect Month 7 back to Month 5.** When students write an algorithm for their survey, remind them: "You already ran this survey. Now you are describing *how* you ran it."
6. **Connect Month 8 back to Month 6.** When students build a data page, remind them: "This is the clean dataset you built in Month 6. Now you are displaying it to the world."
7. **Keep computers doing what they are best at.** Spreadsheets calculate. Browsers display. Algorithms organize. Let each tool do its job rather than fighting against it.
8. **Publish with pride.** Even if the page is simple, a live URL or a shared file gives students something real to point to. That pride fuels motivation for the full-year final project.

---

## 📦 Quick-Reference Handout (for Students)

### "I Forgot the Terms..." — Crash Sheet

**Algorithms:**
- An **algorithm** = a step-by-step recipe for solving a problem
- **Sequence** = the order of steps (order matters!)
- **Input** = what you start with
- **Output** = what you end up with
- **Pseudocode** = plain-English "fake code" that describes the process
- **Debug** = find and fix errors in your process

**Flowcharts:**
- **Oval** = Start / End
- **Rectangle** = Do something
- **Diamond** = Decision (yes / no)
- **Parallelogram** = Input / Output
- **Arrow** = Direction of flow

**HTML Basics:**
- Every HTML file starts with `<!DOCTYPE html>`
- `<html>` wraps the whole page
- `<head>` holds background info (title, meta tags)
- `<body>` holds everything visible
- `<h1>` = biggest heading, `<h2>` = sub-heading
- `<p>` = paragraph
- `<a href="...">` = link
- `<img src="..." alt="...">` = image
- Always close tags: `<p>` ... `</p>`

**Navigation:**
- `href="page.html"` = link to a file in same folder
- `href="#id"` = jump to a section on the same page
- `id="name"` = label an element so you can link to it
- Every page should link back to the home page

**Common HTML Mistakes:**
1. Missing `>` on an opening tag → page breaks
2. Missing closing tag → next element gets swallowed
3. Saved as `.txt` instead of `.html` → will not open as a webpage
4. Image file not in same folder → image shows as a broken icon

---

## 🔄 End-of-Milestone Reflection (For Students)

Answer these questions honestly — this is for you, not for a grade:

1. When you first saw an HTML file, what did you expect it to look like? How was it different?
2. Think of a time you tried to explain a research process to someone. How was that similar to writing pseudocode?
3. What is one algorithm you use every day that you could write out as steps?
4. When you built your flowchart, which shape did you use the most? Why?
5. What is one thing you wish you had known about HTML before you started?
6. How is organizing a website similar to organizing a research paper?
7. Who helped you the most with HTML or algorithms — a peer, a video tutorial, the teacher?
8. What is one skill from Months 7–8 that you think you will use again in the future?

---

## 📚 Appendix: Suggested Resources for Teachers

- **W3Schools HTML Tutorial** (w3schools.com/html) — beginner-friendly interactive lessons
- **MDN Web Docs** (developer.mozilla.org) — the most trusted reference for HTML (advanced, but useful for teachers)
- **Code.org Algorithm Practices** — puzzles and games that teach algorithmic thinking without requiring programming
- **Draw.io / diagrams.net** — free tool for creating clean flowcharts
- **Lucidchart** — another flowchart option with flowchart templates for beginners
- **Neocities** (neocities.org) — free, simple web hosting ideal for student projects
- **Netlify Drop** (app.netlify.com/drop) — drag-and-drop website publishing, no account required
- **GitHub Pages** — free hosting if the class uses GitHub
- **HTML Validator** (validator.w3.org) — checks HTML files for errors
- **"How to Build a Simple Website" videos** — search YouTube for beginner HTML tutorials
- **"Algorithm Basics" by BBC Bitesize** — excellent beginner explanations with everyday examples
- **Scratch** (scratch.mit.edu) — visual programming environment that reinforces algorithmic thinking before HTML
- **Google Sites** — alternative for students who want to avoid code and use a drag-and-drop builder (use as a "plan B" or comparison)

---

*Document created: 2026-06-04 | Course Phase: Months 7–8 of 12 | Preceded by: Months 5–6 lesson completed*
