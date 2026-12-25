# NyayaAI — deployment-oriented MVP
Python FastAPI, responsive browser UI, SQLite, OpenAI vision and embeddings. No public hosting or complete legal corpus included. Do not use real confidential documents in this prototype.

## Run locally
Python 3.11+; pip install -r requirements.txt. Set OPENAI_API_KEY in your environment. Create a manifest JSON array with objects {"path":"/path/to/official.pdf","title":"Constitution of India","url":"https://legislative.gov.in/"}. Use actual official PDF links where available. Run `python ingest.py manifest.json` then `uvicorn app:app --host 127.0.0.1 --port 8000`. Open http://localhost:8000. Register then sign in. Redact documents before uploading. Docker: copy .env.example to .env, configure key, build after ingestion, docker compose up --build.

## Limits and launch gates
Single-instance SQLite and in-memory vector search, not PostgreSQL/Qdrant. No background jobs, agent orchestration, malware scanner, MFA, rate limiting, encrypted database, legal version filtering, citation entailment validation or external security review. Add these, HTTPS, secret management, retention controls, backups, legal expert evaluation and load testing before public deployment. Source links are manifest-provided; administrator must verify authenticity and currency. Raw uploaded files are not intentionally persisted; reviewed text may be included in stored AI reports. Provider retention applies. Case deletion is logical database deletion, not guaranteed physical erasure. API calls are untested here. No claim of production readiness.

## Source code guide

- `static/index.html`: semantic page structure and form controls.
- `static/styles.css`: layout and responsive styling.
- `static/app.js`: browser events, API calls and report rendering.
- `app.py`: authentication, document extraction, retrieval and case endpoints.
- `ingest.py`: PDF ingestion and embedding index generation.

This edition reorganizes and formats the existing MVP; it does not add production infrastructure.

## Modular architecture

`core/` configuration, database, security and schemas; `api/` HTTP routes; `documents/` upload rendering and vision; `rag/` individual ingestion and inference stages. Run `python -m unittest discover -s tests` for offline tests. Existing UI and API routes are retained. Citation validation checks IDs only.
