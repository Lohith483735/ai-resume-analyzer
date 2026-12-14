# ResumeIQ — AI Résumé Analyzer

A local-first résumé feedback tool for job seekers. Compare a PDF résumé against a job description using transparent skill matching and optional Ollama-generated feedback.

## Features
- Extract text from text-based PDFs
- Identify requested, matched and missing technical skills
- Calculate an explainable skill coverage percentage
- Optional local LLM feedback
- No paid API required

## Screenshots

### Dashboard
![ResumeIQ dashboard](Screenshot%202026-12-14%20152659.png)

### Skill analysis
![Skill coverage and matched and missing skills](Screenshot%202026-12-14%20152954.png)

## Setup
Python 3.10+ recommended.

```powershell
git clone https://github.com/Lohith483735/ai-resume-analyzer.git
cd ai-resume-analyzer
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

For optional AI feedback, install Ollama and run `ollama pull llama3.2:3b`. Keep Ollama running locally.

## Tests
Run `python -m unittest discover -s tests`.

## Limitations
The score measures coverage of a fixed technical skill vocabulary, not ATS ranking or hiring probability. Scanned PDFs require OCR, which is not included. AI feedback can be inaccurate; never invent qualifications. Uploaded résumés are processed in memory and are not intentionally saved by the application. Use fictional résumés for demos. This prototype is intended for personal local use, not automated hiring decisions.

## Validation
- Five unit tests passed locally on Windows (0 failures).
- Manually verified PDF upload, text extraction, skill matching, score calculation and local Ollama feedback.
- Example demo: 6 of 25 requested skills matched (24% coverage).
- AI feedback may misstate dates, skills or achievements; verify every suggestion before use.

## Author
[Lohith](https://github.com/Lohith483735)
