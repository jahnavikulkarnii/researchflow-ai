# 📚 ResearchFlow AI

[![Tests](https://github.com/jahnavikulkarnii/researchflow-ai/actions/workflows/tests.yml/badge.svg)](https://github.com/jahnavikulkarnii/researchflow-ai/actions/workflows/tests.yml)

**A workspace for reading scientific papers faster:** upload a PDF, get its text, and (planned) structured summaries, questions about the paper and side-by-side comparison of two papers.

> **Status: early prototype.** PDF text extraction and the Streamlit interface work. The AI model is **not connected yet**: the summary, question-answering and comparison functions currently return placeholder text that shows the planned structure.

---

## What works today

| Part | Status | Where |
|---|---|---|
| Upload a PDF and extract its text (PyMuPDF) | ✅ Working | `pdf_parser.py` |
| Streamlit layout: upload, summary sections, "Ask the paper" box | ✅ Working | `app.py` |
| Input checks: empty question, no paper uploaded, missing second paper, corrupted or non-PDF file | ✅ Working | `qa.py`, `summarizer.py`, `comparator.py`, `pdf_parser.py` |
| Structured summary (executive summary, key findings, methodology, limitations, future research) | 🟡 Placeholder output | `summarizer.py` |
| Ask the paper (natural-language questions) | 🟡 Placeholder output | `qa.py` |
| Compare two papers (objectives, methods, findings, limitations) | 🟡 Placeholder output | `comparator.py` |

## Planned design

```text
             Research paper (PDF)
                      │
                      ▼
                 PDF parser
                      │
                      ▼
                Extracted text
                      │
          ┌───────────┼───────────┐
          ▼           ▼           ▼
       Summary       Q&A      Comparison
          │           │           │
          └───────────┼───────────┘
                      ▼
               Streamlit UI
```

Each feature is a separate function with a fixed output shape (for example, the summary always has the same five sections), so the AI model can be plugged in later without changing the interface.

## Tech stack

Python · Streamlit · PyMuPDF · pytest. Planned: an LLM API (`openai`, with the key read from the environment through `python-dotenv`).

## How to run

Requires Python 3.11 or newer.

```bash
git clone https://github.com/jahnavikulkarnii/researchflow-ai
cd researchflow-ai
pip install -r requirements.txt
streamlit run src/app.py
```

## Tests

```bash
pip install pytest
pytest
```

11 tests cover PDF extraction (multi-page text, a blank page, a corrupted file), the input checks, and the fixed output shape of the summary and comparison. GitHub Actions runs them on every push.

## Project layout

```text
src/
  app.py              Streamlit interface
  core/
    pdf_parser.py     PDF → text (PyMuPDF); clear error for unreadable files
    summarizer.py     Five-section summary (placeholder until the model is connected)
    qa.py             Ask the paper (placeholder)
    comparator.py     Compare two papers (placeholder)
tests/                pytest tests for every module
pytest.ini            lets tests import modules the same way app.py does
```

## Roadmap

1. Connect an LLM for summaries and question answering, grounded in the extracted text
2. Add paper comparison to the interface
3. Handle long papers by splitting them into sections

## License

Apache License 2.0
