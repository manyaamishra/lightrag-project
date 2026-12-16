# Local Multimodal LightRAG — reconstructed starter project

This ZIP reconstructs the LightRAG project discussed previously. It is a starter implementation, **not a recovery of your original source-code folder**.

## Intended architecture

- **LLM:** Ollama `llama3.1`
- **Embedding model:** Ollama `nomic-embed-text` (768 dimensions as previously configured)
- **RAG:** LightRAG, with local storage at `./lightrag_storage_ollama`
- **Ingestion:** asynchronous document ingestion and querying
- **Document parsing:** PDF, DOCX, TXT and Markdown text extraction
- **Interfaces:** FastAPI API and Streamlit UI
- **Optional integrations:** Neo4j and ChromaDB connection helpers are included as adapters/examples. The earlier conversation did not establish a confirmed, tested LightRAG storage configuration combining both, so they are not silently presented as active LightRAG backends.

## Project layout

```text
lightrag_project/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── rag_engine.py
│   ├── document_parser.py
│   ├── api.py
│   ├── streamlit_app.py
│   ├── neo4j_adapter.py
│   └── chroma_adapter.py
├── data/
│   └── documents/
├── scripts/
│   ├── ingest_folder.py
│   └── query_cli.py
├── storage/
├── .env.example
├── requirements.txt
└── README.md
```

## 1. Requirements

- Python 3.10 or newer (check the LightRAG release you install)
- Ollama installed and running
- Sufficient RAM for the chosen local LLM
- Optional: Neo4j and ChromaDB services if you intend to use the adapters

## 2. Ollama setup

```bash
ollama pull llama3.1
ollama pull nomic-embed-text
ollama list
```

Make sure Ollama is available at `http://localhost:11434`.

## 3. Environment setup

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell blocks activation, run the environment's Python directly:
```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Edit `.env` to match your local model tags and service URLs.

## 4. Add documents

Put PDF, DOCX, TXT or Markdown files inside `data/documents/`.

Run:
```bash
python -m scripts.ingest_folder
```

## 5. Query the knowledge base

```bash
python -m scripts.query_cli "Summarize the key points in the documents."
```

Supported LightRAG query modes in this starter:
- `naive`
- `local`
- `global`
- `hybrid`

Example:
```bash
python -m scripts.query_cli "What are the main themes?" --mode hybrid
```

## 6. Run interfaces

FastAPI:
```bash
uvicorn app.api:app --reload
```
Open `http://127.0.0.1:8000/docs`.

Streamlit:
```bash
streamlit run app/streamlit_app.py
```

## 7. Storage and integrations

The primary LightRAG storage is configured using LightRAG's own storage configuration and the `WORKING_DIR` setting. This project uses a local working directory by default.

`neo4j_adapter.py` and `chroma_adapter.py` are optional standalone integration examples. They do not automatically replace LightRAG's graph/vector storage. To make Neo4j/ChromaDB the actual LightRAG backends, configure storage classes supported by the exact LightRAG version installed and verify the API against that version's documentation.

## 8. Version compatibility warning

LightRAG has changed its APIs and storage configuration across releases. The code follows the commonly used `LightRAG`, `QueryParam`, `EmbeddingFunc`, `ollama_model_complete`, `ollama_embed`, `initialize_storages`, `ainsert`, `aquery`, and `finalize_storages` pattern. If your installed release exposes a different API, pin a compatible release and adjust the imports/configuration. Do not move `finalize_storages()` inside the per-document loop.

## 9. Important implementation notes

- `rag_engine.py` initializes storage once and finalizes it on shutdown.
- `document_parser.py` extracts text before ingestion; it is not a vision model and does not perform OCR on image-only PDFs.
- For scanned PDFs, add OCR (for example Tesseract) before ingestion.
- Do not commit `.env`, API keys, or private documents.
- The original project's exact `config.py`, `embedder.py`, and Neo4j/Chroma wiring were not available in this chat; these files are reconstructed examples.
