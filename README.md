# ⚖️ NyayaAI

### AI-powered legal assistance with Retrieval-Augmented Generation

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi) ![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-222222) ![Status](https://img.shields.io/badge/Status-Functional_Prototype-orange)

NyayaAI is a local-first legal research assistant designed to help users understand Indian legal issues, explore relevant source passages and identify potential evidence requirements. It combines semantic retrieval with a locally hosted language model to generate structured, source-linked reports.

> **Project status:** End-to-end prototype. Registration, login, case retrieval and report generation have been demonstrated. Legal retrieval quality and citation support require further validation. Not a substitute for a qualified lawyer.

## Architecture & workflow



NyayaAI uses a modular Retrieval-Augmented Generation (RAG)
architecture to analyze legal problems using official legal
documents and locally hosted language models.

```mermaid
flowchart TD
    subgraph A["01 · Offline Knowledge Ingestion"]
        A1["Official Legal PDFs"]
        A2["Extract, Preprocess & Chunk"]
        A3["MiniLM Embeddings"]
        A1 --> A2 --> A3
    end

    subgraph B["02 · Online Case Analysis"]
        B1["User Legal Problem"]
        B2["FastAPI · Session Validation"]
        B3["Query Construction"]
        B1 --> B2 --> B3
    end

    A3 --> C[("Local JSON Vector Index")]
    C --> D["Semantic Retrieval"]
    B3 --> D

    subgraph E["03 · RAG Generation & Validation"]
        D --> E1["Ollama · Qwen 2.5 3B"]
        E1 --> E2["Citation ID Checks"]
        E2 --> E3["Evidence Formatting"]
    end

    E3 --> F["Legal Report · Sources · Limitations"]
    F --> G[("SQLite · Saved Cases & Sessions")]
    B2 -.-> G

    D -.- H["Planned Enhancements<br/>Hybrid Search · Reranking<br/>FIR OCR · Citation Support Checks"]

    classDef input fill:#1e3a5f,stroke:#60a5fa,color:#ffffff
    classDef storage fill:#115e59,stroke:#2dd4bf,color:#ffffff
    classDef process fill:#312e81,stroke:#818cf8,color:#ffffff
    classDef output fill:#14532d,stroke:#4ade80,color:#ffffff
    classDef planned fill:#374151,stroke:#9ca3af,color:#ffffff,stroke-dasharray:5 5

    class A1,A2,A3,B1,B2,B3 input
    class C,G storage
    class D,E1,E2,E3 process
    class F output
    class H planned
```

### ⚙️ Workflow Explanation

| Stage | Component | Responsibility |
|---|---|---|
| 01 | Knowledge Ingestion | Extract and preprocess official legal documents. |
| 02 | Embedding Generation | Convert text chunks into MiniLM vector embeddings. |
| 03 | Vector Index | Store document embeddings locally in JSON format. |
| 04 | API Processing | Authenticate users and construct legal queries. |
| 05 | Semantic Retrieval | Retrieve relevant legal passages. |
| 06 | LLM Generation | Generate contextual responses using Qwen 2.5 3B through Ollama. |
| 07 | Citation Validation | Check citation IDs and format supporting evidence. |
| 08 | Report Generation | Present legal analysis, sources and limitations. |
| 09 | Persistent Storage | Manage saved cases and sessions using SQLite. |

### 🚀 Planned Enhancements

- Hybrid search using keyword and vector retrieval.
- Document reranking for improved retrieval relevance.
- OCR-based FIR document processing.
- Citation support and factual consistency checks.

> **Disclaimer:** NyayaAI provides informational legal assistance
> and is not a substitute for professional legal advice.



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
