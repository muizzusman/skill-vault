---
name: let-me-cook
description: Solve an attached unsolved assignment questionnaire into a ready-to-upload Word .docx in a strict plain academic format. Use on /let-me-cook or when asked to solve or write an assignment.
---

# Let Me Cook

Input: an unsolved assignment questionnaire (PDF, DOCX, image or pasted text) from the instructor.
Output: one solved .docx, written in the voice of a 7th semester BS Software Engineering student, ready to upload. The user adds their own cover page, so never make one.

## 1. Read the questionnaire

- Read the whole file before writing anything. For images or scanned PDFs, read every page visually.
- Note the course name, assignment number, every question and sub-part, the marks for each, and every instruction (word limits, required diagrams, required references, format demands, deadline notes).
- The instructor's explicit instructions override this skill's defaults. If they conflict (for example, "use Times New Roman"), follow the instructor and mention it in one line when you deliver.
- Ask the user (AskUserQuestion, at most 3 questions) only if something blocks a correct answer: an unreadable question, missing data, an unclear scope, or a choice between two very different readings. Otherwise solve straight away.

## 2. Solve

- Answer every question and every sub-part in the original order and numbering. Skip nothing.
- Scale the length to the marks unless a word limit is given: 1 to 2 marks is 40 to 80 words, 3 to 5 marks is 120 to 250 words, 6 to 10 marks is 300 to 600 words, and above 10 marks is a fuller answer with subheadings.
- Be correct before being stylish. For numericals, show every step and give units. For design questions, make reasonable assumptions and state them in one line.
- Code must be complete, compile and run. If the language runs in the sandbox, execute it before including it. Use short comments of the kind a student writes, and no comment on every line.
- Add references only if the question asks for them. Use the style the instructor names, or IEEE if none is named. Cite only real sources you have checked, and never invent one.
- Add a diagram whenever the question asks for one or the topic clearly needs it (UML, ERD, DFD, flowchart, architecture, and so on). See section 4.

## 3. Write like a real 7th semester student (humanize)

- Use clear, confident and slightly plain academic English (British spelling). The writer knows the material but is not a textbook.
- Keep the voice mostly impersonal, with an occasional natural "I think", "in my view" or "we can see". Do not use it in every answer.
- Vary sentence length. Mix short direct sentences with longer explanations. Do not open every paragraph the same way.
- Explain things the way a student would to a classmate: one concrete example per concept. Use a local example now and then (Daraz, JazzCash, Careem, the university LMS), but not in every answer.
- Avoid AI tells. Do not use these words or phrases: delve, tapestry, realm, landscape, pivotal, crucial role, seamless, robust, leverage, harness, unlock, elevate, navigate, game-changer, "it is important to note", "it's worth noting", "in today's fast-paced world", moreover, furthermore. Use "In conclusion" at most once in the whole document.
- Avoid AI patterns too: lists of three adjectives, "not only X but also Y" habits, a summary sentence ending every answer, rhetorical questions, and starting with "Certainly" or by restating the question.
- Characters: never use the em dash or en dash. Use a comma, a full stop, brackets or the word "to" instead (as in "pages 4 to 7"). Use only straight quotes and apostrophes (' "), three full stops instead of the ellipsis character, and no emoji, arrows, ticks, typed bullet symbols, non-breaking spaces or zero-width characters. In plain text, write "->" only inside code.
- Do not add deliberate typos.

## 4. Document format (strict)

Read the docx skill's SKILL.md first and build with docx-js. Settings:

| Item | Rule |
|---|---|
| Page | US Letter, margins 0.5 inch (720 twips) on all sides |
| Font | Arial everywhere. The only exception is code blocks, which use Consolas |
| Sizes | 12pt body and code (size 24). Question heading 14pt (28). Use 16 to 18pt (32 to 36) only for section titles such as "Part A", if the paper has parts |
| Spacing | 1.15 line spacing everywhere (line 276), 6pt after paragraphs, 12pt before each question heading |
| Colour | Black text only. No highlights, shading, coloured borders or coloured headings |
| Alignment | Justify body paragraphs. Left-align headings, code, lists and table cells. Centre figures and captions |
| Footer | Page number only, centred, Arial 12pt. No header |
| Cover | None. Page 1 starts with Question 1 |

Layout of each question:
1. A heading line in 14pt bold: `Question 1` followed by `(5 marks)` if marks are given.
2. The full question text restated in 12pt bold. Keep the instructor's wording.
3. The answer in 12pt regular, justified.
4. Sub-parts: a `(a)` label with the sub-question in 12pt bold, then its answer. Short subheadings inside long answers are also 12pt bold.

Minimal styling:
- Bold is for headings only. Avoid italics except for book or paper titles.
- Bullets or numbered lists only where they help, such as steps or short points. Use real list numbering, never typed symbols, and nest no more than one level.
- Tables only for comparisons or data: single 1pt black borders, a bold header row, no fill, and widths set in DXA.
- Code blocks: Consolas 12pt, left-aligned, with no background shading. Put the language name in a bold line above if it is not obvious.
- Equations: write them inline as plain text with superscript and subscript runs. Use no images for simple maths.

Diagrams (the only place colour is allowed, and black and white is still preferred):
- Draw them with Graphviz (`dot`), or with matplotlib if Graphviz is missing. Use black lines, white fill, Arial labels and correct notation for the diagram type (UML, Crow's Foot ERD, standard flowchart shapes).
- Export as PNG at 200 dpi or more, insert at no more than 7 inches wide, centred.
- Put a caption below in 12pt Arial, centred: `Figure 1: Use case diagram of the library system`. Refer to it in the text.
- Open every rendered PNG and look at it before inserting. Fix overlapping labels, cut-off text and wrong arrowheads.

## 5. Verify, then deliver

1. Save the checker below as `check_docx.py` and run `python3 check_docx.py <file>.docx`. Fix everything it reports and rerun until it prints PASS.
2. Convert to PDF with LibreOffice (as in the docx skill), render the pages to images, and look at them all. Check for overflowing code, broken tables, orphaned headings at the bottom of a page, the diagram placement and the page numbers.
3. Reread the text once as a strict examiner. Check that every question and sub-part is answered, that marks match length, that there are no factual errors and that nothing sounds robotic.
4. Name the file `<CourseShortName>_Assignment<N>.docx` (for example `SDA_Assignment3.docx`) and send it with SendUserFile.
5. Reply in at most 3 lines: the file, any assumptions made, and anything the user must add or check (for example, "Q4 asks for your own lab output, so I left a placeholder").

```python
import re, sys, zipfile
z = zipfile.ZipFile(sys.argv[1])
parts = {n: z.read(n).decode("utf8") for n in z.namelist() if re.match(r"word/(document|footer\d*|header\d*)\.xml$", n)}
doc = parts["word/document.xml"]; allxml = "".join(parts.values())
text = " ".join(re.sub(r"<[^>]+>", "", m) for m in re.findall(r"<w:t[^>]*>.*?</w:t>", doc))
issues = []
BAD = {"—": "em dash", "–": "en dash", "‒": "figure dash", "―": "bar", "‘": "curly quote",
       "’": "curly quote", "“": "curly quote", "”": "curly quote", "…": "ellipsis char",
       " ": "nbsp", "​": "zero-width", "→": "arrow", "←": "arrow", "⇒": "arrow",
       "•": "typed bullet", "✓": "tick"}
for ch, name in BAD.items():
    if ch in text: issues.append(f"{name} (U+{ord(ch):04X}) x{text.count(ch)}")
if re.search(r"[\U0001F300-\U0001FAFF☀-➿]", text): issues.append("emoji/symbol")
PHRASES = ["delve", "tapestry", "it is important to note", "worth noting", "in today's", "fast-paced", "seamless",
           "leverage", "robust", "realm", "landscape", "pivotal", "game-changer", "furthermore", "moreover",
           "unlock", "harness", "elevate", "navigat", "crucial role"]
low = text.lower()
issues += [f"AI-ish phrase '{p}' x{low.count(p)}" for p in PHRASES if p in low]
if low.count("in conclusion") > 1: issues.append("'in conclusion' used more than once")
fonts = set(re.findall(r'w:(?:ascii|hAnsi|cs)="([^"]+)"', allxml)) - {"Arial", "Consolas"}
if fonts: issues.append(f"other fonts: {fonts}")
sizes = {int(s) for s in re.findall(r'<w:sz w:val="(\d+)"', allxml)} - set(range(24, 37))
if sizes: issues.append(f"sizes outside 12-18pt: {sorted(s / 2 for s in sizes)}")
cols = set(re.findall(r'<w:color w:val="(\w+)"', doc)) - {"000000", "auto"}
if cols: issues.append(f"non-black text: {cols}")
if re.search(r'<w:shd [^>]*w:fill="(?!FFFFFF|auto)', doc): issues.append("shading found")
m = re.search(r"<w:pgMar ([^>]+)>", doc)
for side in ("top", "bottom", "left", "right"):
    v = m and re.search(rf'w:{side}="(\d+)"', m.group(1))
    if v and v.group(1) != "720": issues.append(f"{side} margin {v.group(1)}, want 720")
sp = set(re.findall(r'<w:spacing [^>]*w:line="(\d+)"', doc)) - {"276"}
if sp: issues.append(f"line spacing not 1.15: {sp}")
print("PASS" if not issues else "FIX:\n- " + "\n- ".join(issues))
```

The docx-js default style sets Arial 12pt, black and line 276 once, so every run inherits it:
`styles: { default: { document: { run: { font: "Arial", size: 24, color: "000000" }, paragraph: { spacing: { line: 276, after: 120 } } } } }`
