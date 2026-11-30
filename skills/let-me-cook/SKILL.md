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
| Alignment | Justify body paragraphs. Left-align headings, code, lists and table cells. Centre diagrams |
| Header | None, on any page |
| Footer | Page number only, centred, Arial 12pt, on every page except the first. Set `titlePage: true` and give the first page an empty footer, so the cover page the user adds later gets no number |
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
- Keep diagrams simple: only the elements the question needs, with no title, legend or decoration inside the image.
- Export as PNG at 200 dpi or more, insert at no more than 7 inches wide, centred.
- No caption, figure number or alt-text line below the diagram. The sentence before it introduces it (for example, "The use case diagram for the system is shown below.").
- Open every rendered PNG and look at it before inserting. Fix overlapping labels, cut-off text and wrong arrowheads.

## 5. Verify, then deliver

1. Save the checker below as `check_docx.py` and run `python3 check_docx.py <file>.docx`. Fix everything it reports and rerun until it prints PASS.
2. Convert to PDF with LibreOffice (as in the docx skill), render the pages to images, and look at them all. Check for overflowing code, broken tables, orphaned headings at the bottom of a page and the diagram placement. Page 1 must have no number and no header, and page 2 onwards must be numbered.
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
BAD = {chr(c): n for c, n in [(0x2014, "em dash"), (0x2013, "en dash"), (0x2012, "figure dash"), (0x2015, "bar"),
       (0x2018, "curly quote"), (0x2019, "curly quote"), (0x201C, "curly quote"), (0x201D, "curly quote"),
       (0x2026, "ellipsis char"), (0xA0, "nbsp"), (0x200B, "zero-width"), (0x2192, "arrow"), (0x2190, "arrow"),
       (0x21D2, "arrow"), (0x2022, "typed bullet"), (0x2713, "tick")]}
for ch, name in BAD.items():
    if ch in text: issues.append(f"{name} (U+{ord(ch):04X}) x{text.count(ch)}")
if any(0x1F300 <= ord(c) <= 0x1FAFF or 0x2600 <= ord(c) <= 0x27BF for c in text): issues.append("emoji/symbol")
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
if "<w:headerReference" in doc: issues.append("header found, remove it")
if not re.search(r'<w:titlePg(?! w:val="(false|0)")', doc): issues.append("first page footer not disabled, set titlePage: true")
if re.search(r"\bfig(ure)?\.?\s*(no\.?\s*)?\d", low): issues.append("figure caption/number found, remove it")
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

Footer setup in the section (no `headers` key at all):
`properties: { titlePage: true, page: { margin: { top: 720, bottom: 720, left: 720, right: 720 } } }`
`footers: { first: new Footer({ children: [new Paragraph("")] }), default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT] })] })] }) }`
