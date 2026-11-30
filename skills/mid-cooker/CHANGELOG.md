# Changelog

## 1.0.0 (2026-11-30)
- First version: reads every attached slide deck (.pptx, .docx, .pdf), including notes, tables and image-only slides, and checks every slide was read.
- Builds 2-3 non-overlapping 25-mark, 60-minute UMT-style mids, each on a different mark pattern (5x5, 7+7+8+3, 10(5x2)+3x5, 10(5x2)+7+8, 6+6+6+7).
- Theory and scenario questions only, plus numericals with new values when the slides have them; no MCQs, diagrams or choice questions.
- Strict slides-only rule: every question and answer point cites its deck and slide.
- Two PDFs per paper: the question paper, and a key with model answers, marking scheme and coverage map. CLO column only when the source lists CLOs.
- Numerical answers verified in Python; final checklist and visual render check before delivery.
