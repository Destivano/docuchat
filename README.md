# DocuChat

DocuChat is a fully local Retrieval-Augmented Generation (RAG) app that lets you chat with your own PDF documents. It chunks and embeds your files with `sentence-transformers`, stores the vectors in a local ChromaDB collection, retrieves the most relevant chunks for a given question, and passes them as context to a locally-running `llama3.2:3b` model via Ollama — so your documents and questions never leave your machine. A Streamlit UI talks to a FastAPI backend that wraps the whole retrieval + generation pipeline behind a single `/chat` endpoint.

## Screenshots

Streamlit chat UI:

![DocuChat Streamlit UI](streamlit_ui_docuchat.png)

CLI mode (`python3 rag.py`), answering a question grounded in an ingested PDF, with retrieval done in under a second:

![DocuChat CLI](rag.png)

## Architecture

![DocuChat pipeline](pipeline.png)

**Flow:**
1. `ingest.py` reads PDFs from `data/`, splits them into overlapping text chunks, embeds them with `all-MiniLM-L6-v2`, and stores them in a persistent ChromaDB collection (`chroma_db/`).
2. `rag.py` embeds the incoming question, retrieves the top-5 most similar chunks from ChromaDB, and builds a prompt that instructs the model to answer using only that context (with source citations).
3. `app.py` exposes this as a FastAPI `POST /chat` endpoint.
4. `ui.py` is a Streamlit chat interface that calls the FastAPI backend and renders the conversation.
5. The actual text generation happens through a local [Ollama](https://ollama.com) server running `llama3.2:3b`.

## Setup

**Prerequisites:** Python 3.13, [Ollama](https://ollama.com) installed and running.

```bash
# 1. Clone the repo
git clone github.com/Destivano/docuchat
cd docuchat

# 2. Create a virtual environment and install dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Pull the local LLM
ollama pull llama3.2:3b

# 4. Add your PDFs to data/, then build the vector index
python3 ingest.py

# 5. Run the API
fastapi run app.py --port 8000
# or with Docker: docker compose up --build

# 6. In a separate terminal, run the UI
streamlit run ui.py
```

Open the Streamlit URL printed in the terminal (usually `http://localhost:8501`) and start asking questions about your documents.
