# 📚 ResearchFlow AI

**A workspace for reading scientific papers faster:** upload a PDF, get its text, and (planned) structured summaries, questions about the paper and side-by-side comparison of two papers.

> **Status: early prototype.** PDF text extraction and the Streamlit interface work. The AI model is **not connected yet**: the summary, question-answering and comparison functions currently return placeholder text that shows the planned structure.

---

## What works today

| Part | Status | Where |
|---|---|---|
| Upload a PDF and extract its text (PyMuPDF) | ✅ Working | `pdf_parser.py` |
| Streamlit layout: upload, summary sections, "Ask the paper" box | ✅ Working | `app.py` |
| Input checks: empty question, no paper uploaded, missing second paper | ✅ Working | `qa.py`, `summarizer.py`, `comparator.py` |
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

## Known issue

Some files were uploaded into nested `src/src/core/...` folders by mistake, so `app.py` and the tests can't import the core modules yet. The next step is to move them into one `src/core/` package, fix the imports and get the tests running in CI.

## Roadmap

1. Clean up the folder structure; make the app and tests run
2. Connect an LLM for summaries and question answering, grounded in the extracted text
3. Add paper comparison to the interface
4. Handle long papers by splitting them into sections

## License

Apache License 2.0
