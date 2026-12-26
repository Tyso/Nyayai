# ⚖️ NyayaAI

### AI-powered legal assistance with Retrieval-Augmented Generation

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi) ![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-222222) ![Status](https://img.shields.io/badge/Status-Functional_Prototype-orange)

NyayaAI is a local-first legal research assistant designed to help users understand Indian legal issues, explore relevant source passages and identify potential evidence requirements. It combines semantic retrieval with a locally hosted language model to generate structured, source-linked reports.

> **Project status:** End-to-end prototype. Registration, login, case retrieval and report generation have been demonstrated. Legal retrieval quality and citation support require further validation. Not a substitute for a qualified lawyer.

## Architecture & workflow
<img width="1934" height="1590" alt="workflow" src="https://github.com/user-attachments/assets/715e72f3-2856-4ed2-8945-d71cb221390b" />


The offline ingestion pipeline extracts legal text, splits it into chunks, generates embeddings and stores a local vector index. At runtime, FastAPI authenticates the user, retrieves passages relevant to the case, sends them to Qwen through Ollama and returns a structured report. SQLite stores accounts, sessions and cases.

## Features

| Feature | Status |
|---|---|
| Registration and session-based login | Demonstrated |
| Local semantic retrieval and generation | Demonstrated |
| Structured reports and source passage display | Demonstrated |
| Saved case workspace and JSON export | Implemented in UI; full testing pending |
| FIR image extraction / OCR | Planned or not yet verified |
| Hybrid BM25 + vector search and reranking | Planned |
| Legal citation entailment and expert evaluation | Planned |

## Technology stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| API | FastAPI, Uvicorn, Pydantic |
| Storage | SQLite, local JSON vector index |
| PDF processing | PyMuPDF |
| Embeddings | Sentence Transformers — all-MiniLM-L6-v2 |
| Generation | Ollama — qwen2.5:3b |
| Planned OCR | Tesseract |

## Project structure

```text
Nyayaai/
├── app.py                 # FastAPI entry point
├── ingest.py              # Knowledge ingestion
├── manifest.json          # Legal document metadata
├── core/                  # Configuration, database, security, schemas
├── api/                   # Authentication, cases, document endpoints
├── rag/
│   ├── loader.py
│   ├── preprocessing.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── query.py
│   ├── retrieval.py
│   ├── prompts.py
│   ├── generation.py
│   ├── citations.py
│   ├── evidence.py
│   └── pipeline.py
├── documents/             # Document processing
├── static/                # Browser interface
├── data/                  # Official legal PDFs (local)
├── legal/index.json       # Generated index
└── docs/workflow.png      # Architecture illustration
```

## Getting started (Windows)

Prerequisites: Python 3.12, Ollama and official legal PDFs. The local model has been used on an 8 GB RAM development machine; performance depends on available memory.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install sentence-transformers ollama pymupdf
ollama pull qwen2.5:3b
```

Ensure Ollama is running and that `rag/embeddings.py` and `rag/generation.py` use the local providers rather than the original OpenAI configuration.

### Build the knowledge index

Place official PDFs in `data/` and list each document in `manifest.json`. Example (replace the URL with the verified direct PDF link):

```json
[
  {
    "path": "data/constitution.pdf",
    "title": "Constitution of India",
    "url": "https://legislative.gov.in/"
  }
]
```

```powershell
python ingest.py manifest.json
```

Recommended corpus expansion: BNS 2023, BNSS 2023, BSA 2023, Consumer Protection Act 2019 and Information Technology Act 2000. Verify applicable versions and amendments through [India Code](https://www.indiacode.nic.in/) and the [Legislative Department](https://legislative.gov.in/).

### Launch the application

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [NyayaAI](http://127.0.0.1:8000) or [Swagger API documentation](http://127.0.0.1:8000/docs). Register with a password of at least 12 characters, sign in, enter a fictional legal problem, select consent and analyze. Sessions expire after one hour in the current implementation.

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/register` | Create account |
| POST | `/api/login` | Obtain session token |
| POST | `/api/logout` | End session |
| GET | `/api/cases` | List saved cases |
| POST | `/api/cases` | Analyze and save case |
| GET / DELETE | `/api/cases/{id}` | Retrieve or delete case |
| POST | `/api/extract` | Document extraction endpoint; local OCR not verified |

Protected endpoints require a valid bearer token.

## Evaluation & roadmap

A test involving a murder complaint retrieved unrelated constitutional passages. This exposed a corpus coverage and retrieval relevance problem rather than a successful legal answer.

- [ ] Expand and verify the criminal-law corpus.
- [ ] Implement section-aware chunking and remove irrelevant footnotes.
- [ ] Add hybrid retrieval, metadata filtering and reranking.
- [ ] Reject low-relevance retrieval results.
- [ ] Validate whether citations actually support claims.
- [ ] Integrate and test local FIR OCR.
- [ ] Evaluate Precision@K, Recall@K, MRR and answer faithfulness.
- [ ] Complete security, privacy, load and legal expert reviews before public deployment.

## Responsible use

Use fictional or redacted cases during development. Do not upload confidential FIRs or personal information. Local processing does not by itself guarantee privacy or security. The prototype has not undergone production security or legal accuracy review. Source IDs are checked for existence, not legal entailment. Consult a qualified lawyer before relying on any output.

---

**NyayaAI** · Legal technology · Generative AI · RAG · Local inference
