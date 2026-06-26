---
name: final-exam-question-bank
description: Create, audit, and polish final-exam review question banks from course PDFs, PPT/PPTX files, scanned past papers, DOCX answer sheets, LaTeX drafts, preview images, and existing study notes. Use when整理期末复习题库, converting scattered course materials into a source-tracked question bank, generating LaTeX/PDF handouts, splitting question and answer versions, checking coverage tables, preserving question IDs, or diagnosing XeLaTeX build and preview issues for Chinese CS/coursework materials.
---

# Final Exam Question Bank

Use this skill to turn scattered exam materials into a compact, source-tracked, printable question bank with a clean verification pass.

## Fast Path

1. Inventory the source folder before writing: past papers, answer sheets, PPT/PDF notes, scans, existing `.tex`, previews, and build logs.
2. Build a module map first: module, core points, priority, recommended question type, source evidence, coverage.
3. Assign stable IDs before expanding content, such as `ZL-01`, `IO-01`, `HB-8254-01`.
4. Keep questions and answers linkable by ID. Prefer one source file with a display switch over two manually maintained files.
5. Compile with XeLaTeX when Chinese text is present.
6. Audit logs and previews before calling the work done.

For detailed structure, read `references/workflow.md` when creating or reorganizing a full question bank.

## Folder Pattern

Prefer this minimal layout:

```text
course-final/
├── source/          # raw papers, PPT/PDF, scans, answer sheets
├── main.tex         # source of truth
├── build/           # aux/log/toc/out/pdf build artifacts
├── preview/         # sampled page images
└── final/           # final PDFs for use
```

If the user already has a layout, preserve it unless files are actively getting confused.

## Question Bank Rules

- Start with coverage, not page count.
- Mark every generated or rewritten question with a source note when possible: `来源`, `考点`, `状态`.
- Use `状态：已核` only after checking the source or answer derivation.
- Use `状态：待核` for OCR, scan-derived, inferred, or reconstructed content.
- Keep calculation answers with enough steps to catch arithmetic mistakes.
- Put short objective answers in compact lists; keep long derivations near their question ID.
- Do not inflate the bank with low-signal duplicate questions. Add variants only when they test a different trap.

## LaTeX Rules

- Use `ctexart` and XeLaTeX for Chinese documents.
- Avoid putting Chinese text inside `\texttt{...}`, math mode, or Latin-only font contexts.
- After compile, inspect the log for `Missing character`, `Undefined`, `Error`, `Overfull`, and serious `Underfull`.
- Render several preview pages: cover/table of contents, first question page, dense table page, answer page, and final page.
- If producing separate versions, use one `.tex` source and toggles for:
  - question-only version
  - question-plus-answer version

## Audit Script

Run `scripts/audit_exam_bank.py` on the question-bank folder when a `.tex` or build log exists:

```bash
python scripts/audit_exam_bank.py /path/to/question-bank
```

Use the report to find missing logs, Chinese font problems, section counts, item counts, and source/status marker coverage.
