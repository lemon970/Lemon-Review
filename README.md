# Final Exam Question Bank Skill

This repository contains one Codex/Claude-compatible skill:

- `final-exam-question-bank/`: create, audit, and polish final-exam review question banks from PDFs, PPTs, scans, past papers, DOCX answers, and LaTeX drafts.

## Validate

```bash
python /path/to/skill-creator/scripts/quick_validate.py final-exam-question-bank
python final-exam-question-bank/scripts/audit_exam_bank.py /path/to/question-bank
```

## Upload To GitHub

```bash
git init
git add .
git commit -m "Add final exam question bank skill"
git branch -M main
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main
```
