---
name: mid-cooker
description: Turn attached lecture slides (.pptx, .docx, .pdf) into 2-3 non-overlapping 25-mark UMT-style mid-term papers as PDFs, each with answer key, marking scheme and coverage map. Use on /mid-cooker or when asked to make a mid from slides.
---

# mid-cooker

Builds practice **mid-term exam papers** for a university course (UMT Sialkot, BS level) from the lecture slides the user attaches. The output must feel like a real 25-mark, ~60-minute mid set by the course teacher, and every question must be answerable **from the attached slides alone**.

Do not ask the user questions before generating. The only exception: if no slide files are attached, ask for them and stop.

---

## Non-negotiable rules

1. **Read everything, predict nothing.** Every slide of every attached file is read before any question is written. No question, answer point, definition, formula, example or fact may come from outside the slides. If you know more about a topic than the slides say, the extra knowledge stays out of both the paper and the key.
2. **Traceable.** Every question and every answer-key point carries a source reference (`Deck name, slide N`). If a point can't be traced, delete it.
3. **Totals are exact.** Each paper totals exactly 25 marks. Sub-parts add up to their question's marks.
4. **Zero overlap across papers.** No question (or reworded version of the same question) appears in two papers. Together the papers should cover the syllabus as widely as possible.
5. **Attempt all.** No internal choice (no "attempt any 4", no "a OR b").
6. **Question types:** only theory/explain questions and scenario/application questions, plus numericals when (and only when) the slides contain numerical methods. No MCQs, no fill-in-the-blanks, no "draw a diagram" questions.
7. **Doable in ~60 minutes.** A well-prepared student must be able to finish the paper in the time.

---

## Workflow

### Step 1 — Extract every slide, completely

Put copies of the attachments in a fresh working folder. Never edit the originals.

For each file, get **all** text, including speaker notes, tables, text boxes, grouped shapes, SmartArt and slide titles, and also look at the slides visually, because diagrams, equations and screenshots often carry content that text extraction misses.

- **.pptx:** extract text with `python-pptx` (walk every shape recursively, including group shapes, tables and `notes_slide`). Also convert to PDF with LibreOffice (`soffice --headless --convert-to pdf`) and render pages with `pdftoppm -r 80 -png`, then view the rendered pages, especially slides that are image-heavy or have little extracted text.
- **.docx:** `pandoc file.docx -t markdown` (keeps tables and lists); render to PDF→PNG the same way if it contains images or equations.
- **.pdf:** `pdftotext -layout`; render pages to PNG and view any page with figures, equations or under ~30 words of text (likely a scanned or image slide).
- **Images with text** (screenshots, scanned slides, equation images): view them and transcribe what they say.

**Completeness check (required before moving on):** for every file, the number of slides/pages you have content for must equal the file's total. Write the counts down, e.g. `Week3_Testing.pptx: 42/42`. If any slide is unreadable, say so in the final reply rather than guessing what it contains.

### Step 2 — Build a content inventory

Write `inventory.md` in the working folder. For each deck, in order, list:

- **Topics and sub-topics** with slide numbers
- **Definitions** (exact wording from the slide)
- **Lists / enumerations** ("5 types of…", "advantages of…"), with item counts
- **Comparisons / differences** the slides make, explicitly or as side-by-side tables
- **Processes / steps / models / phases**
- **Examples and case studies** given in the slides
- **Numerical methods**: formula, variables, units, the worked example's values and answer, and the exact method/steps the slides use
- **Emphasis signals**: content repeated across slides or decks, marked "important"/"note"/"remember", given its own summary slide, given worked examples, or spread across many slides
- **CLOs**: only if a slide (or an attached course outline) literally lists course learning outcomes. Copy them exactly. If none exist, write "No CLOs in source"; the CLO column is then dropped from the papers.

From the inventory, weight each topic as High / Medium / Low using slide count and the emphasis signals above (slide evidence only, no guessing about the teacher).

### Step 3 — Plan the papers

Make **3 papers** by default, each on a **different mark pattern**. Make 2 if the slides are too thin for 3 non-overlapping papers of good quality, and say why in the final reply.

**Pattern bank** (all total 25):

| Pattern | Structure |
|---|---|
| A | Q1–Q5: 5 × 5 marks |
| B | Q1: 7, Q2: 7, Q3: 8, Q4: 3 (short) |
| C | Q1: 10 marks = (a)–(e) × 2 marks; Q2–Q4: 3 × 5 marks |
| D | Q1: 10 marks = (a)–(e) × 2 marks; Q2: 7; Q3: 8 |
| E | Q1–Q3: 6 marks each, Q4: 7 |

Pick the 3 patterns that best suit the content (e.g. many small definitions suit C/D; a few big processes or numericals suit B/D). Questions of 5+ marks may be split into sub-parts (e.g. 5 = 2 + 3; 8 = 3 + 5) as long as the parts are related.

**Distribute topics** before writing anything:

- Draw up a topic × paper grid. Each paper should span the whole syllabus (early, middle and late decks), not cluster in one week.
- High-weight topics: appear in every paper, but through **different sub-topics or angles**, never the same question.
- Medium topics: at least one paper each.
- Low topics: use them for 2-mark parts where possible.
- If the slides contain numericals, each paper gets at least one numerical question/part, worth roughly 5–8 marks.

**Difficulty and purpose mix (per paper):**

- ~70% realistic: the level and style a UMT teacher would typically set from these slides (define/explain/differentiate/list with explanation/describe process).
- ~20% high-probability: the most emphasised topics, tested head-on.
- ~10% stretch: one scenario or application question that's a notch harder than usual but still fully answerable from the slides.

### Step 4 — Write the questions

Match the verb and scope to the marks:

- **2 marks:** define, state, name two, give one difference, what is meant by. One focused point.
- **3 marks:** briefly explain, list and briefly explain three, short comparison.
- **5 marks:** explain with example, differentiate (3–4 points), describe a process/model, a short scenario with a justified answer, a numerical.
- **6–8 marks:** multi-part or deeper question: explain + apply to a scenario, compare across several dimensions, full numerical with interpretation, evaluate the pros and cons of approaches given in the slides.

**Scenario/application questions** describe a short, realistic situation (2–4 sentences, Pakistani or general context is fine) and ask the student to identify, choose, justify or apply a concept **from the slides**. The scenario is new, but the knowledge needed to answer it must be entirely in the slides.

**Numericals:** use the same method, formulas and units as the slides' worked examples, with **new values**. Pick values that give clean-ish answers and are solvable by hand with a basic calculator within the time. Give all data needed. Do not introduce formulas the slides don't contain.

Quality bar for every question:

- Clear and unambiguous, with one defensible answer (or a clear set of acceptable answers).
- No answer hints in the wording; one question must not give away the answer to another in the same paper.
- Uses the slides' own terminology.
- Written in plain exam English, the way a Pakistani university teacher phrases a paper (e.g. "Differentiate between…", "Explain … with the help of an example.", "Consider the following scenario…").

**Time check:** estimate minutes per question (~2.4 min per mark, so 25 marks is about 60 min). If the expected answer for a question can't be written in its time share, cut its scope.

### Step 5 — Write the answer key, marking scheme and coverage map

For each paper:

**Answer key:** exam-length model answers, i.e. what a top student could write in the time. Rough guide: 2 marks ≈ 2–4 lines; 3 marks ≈ 4–6 lines; 5 marks ≈ half a page; 7–8 marks ≈ about one page. Use only slide content. End each answer with its source, e.g. `[Source: Week4_SDLC.pptx, slides 12–15]`.

**Numerical solutions:** full step-by-step working: given → formula → substitution → result with units → one-line interpretation if the slides interpret results. **Verify every numerical answer by computing it in Python**; the key must match the computed value.

**Marking scheme:** for every question/part, list where each mark goes, summing exactly to its marks. E.g. `Definition – 1 | Two characteristics – 2 (1 each) | Relevant example – 2`. For numericals: formula, substitution, correct answer with units, and partial credit for correct method with an arithmetic slip.

**Coverage map:**

1. Per paper: a table `Question | Marks | Topic | Source (deck, slides) | Type (theory / scenario / numerical) | Difficulty (realistic / high-probability / stretch)`.
2. Once, in the last key: a syllabus grid of every inventory topic × Paper A/B/C, so the user can see what each paper tested, plus a short list of **topics not tested in any paper** (so they still revise them).

### Step 6 — Build the PDFs

If a `pdf` skill is available, load it first. Generate with `reportlab` (Platypus), or HTML→PDF if a reliable converter is installed. A4, clean and readable, 11–12 pt body text.

For each paper, produce **two separate PDFs**:

1. `mid-cooker_<Course>_Paper-<A|B|C>.pdf`: the question paper only.
2. `mid-cooker_<Course>_Paper-<A|B|C>_Key.pdf`: answer key, marking scheme and that paper's coverage table. The syllabus grid and untested-topics list go at the end of Paper A's key (or in every key if simpler).

**Question-paper layout** (simple, content first):

- Header: `University of Management and Technology, Sialkot`, `Mid-Term Examination`, course name (from the slides; use the deck title if no course name exists), `Total Marks: 25`, `Time Allowed: 60 minutes`, `Name: ________  Roll No: ________`.
- Instruction line: `Attempt all questions. Marks are shown against each question.`
- Questions as a table or aligned list: `Q# | Question | Marks`, plus a `CLO` column **only if** CLOs were found in the source files.
- Sub-parts labelled (a), (b), … with their own marks.
- Proper formatting for formulas (sub/superscripts), and tables if a question supplies data.
- No answers, sources or difficulty tags on the question paper.

### Step 7 — Check before delivering

Go through every item; fix and re-render if any fails.

- [ ] Slide counts processed = total slides for every file
- [ ] Each paper totals exactly 25; every sub-part sum matches
- [ ] 2–3 papers, each a different pattern
- [ ] No duplicate or near-duplicate questions across papers
- [ ] Every question and key point traces to a cited slide; nothing from outside the slides
- [ ] No MCQs, fill-in-the-blanks, diagram-drawing or choice questions
- [ ] Numericals (if any) use slide methods with new values, and every answer is verified in Python
- [ ] Each paper spans early, middle and late decks
- [ ] Expected answer length fits ~60 minutes
- [ ] Marking schemes sum correctly
- [ ] CLO column present only if the source had CLOs
- [ ] Render every PDF page to PNG and look at it: no overflow, cut-off text, broken symbols or empty pages
- [ ] Spelling and grammar pass on all text

### Step 8 — Deliver

Send all PDFs to the user (paper PDFs first, then keys). Reply briefly:

- One line per paper: its pattern and main topics.
- Slide counts read per file (e.g. `3 decks, 118/118 slides read`).
- Anything unreadable, or any reason fewer than 3 papers were made.
- Suggested use: sit one paper under a 60-minute timer before opening its key.

No long recap of the process.