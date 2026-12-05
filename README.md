# RAG Pipeline

Modular Retrieval-Augmented Generation (RAG) pipeline in Python (`src/` + `app.py`), along with PDF loading and PageIndex vectorless RAG notebooks.

## Repo Structure
- `src/data_loader.py` – Document loading from `data/`
- `src/embedding.py` – Embedding pipeline (`sentence-transformers`)
- `src/vectorstore.py` – Vector indexing and persistence (`faiss_store/`)
- `src/search.py` – `RAGSearch` retrieval and LLM summarization (`langchain-groq`)
- `notebook/document.ipynb` & `notebook/pdf_loader.ipynb` – Document/PDF ingestion notebooks
- `PageIndex_Vectorless_RAG.ipynb` – Vectorless RAG notebook

## Run
```bash
uv sync   # or: pip install -r requirements.txt
python app.py
```
