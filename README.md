# GenAI Experiments

Small hands-on projects I built while learning generative AI: LLM APIs, Streamlit apps, and a Retrieval-Augmented Generation (RAG) pipeline with LangChain.

## What's inside

| File | What it does | Stack |
|---|---|---|
| [`q1.py`](q1.py) | **YouTube Video Summarizer**: paste a YouTube link, it pulls the transcript and summarizes the video in 5 points | Streamlit, `youtube-transcript-api`, xAI Grok (OpenAI-compatible API) |
| [`ragFromScratch.ipynb`](ragFromScratch.ipynb) | **RAG from scratch**: loads a web page, splits it into chunks, embeds them into a Chroma vector store and answers questions using the retrieved context, with LangSmith tracing | LangChain, ChromaDB, OpenAI embeddings, LangSmith |
| [`q2.py`](q2.py) | **Invoice Generator**: a simple form that builds an invoice with totals | Streamlit |
| [`app.py`](app.py) | Minimal OpenAI Responses API example | OpenAI Python SDK |
| [`task.txt`](task.txt) | Roadmap for the next step: a PDF chat app with source citations, memory and MMR retrieval | – |

## How RAG works here

```
Web page ──▶ Loader ──▶ Text splitter ──▶ Embeddings ──▶ Chroma (vector store)
                                                              │
Question ──────────────────────────────▶ Retriever (top-k chunks)
                                                              │
                                           Prompt + context ──▶ LLM ──▶ Answer
```

## Run it locally

```bash
git clone https://github.com/Ankit-dmc/gen-ai-rag.git
cd gen-ai-rag
python3 -m venv venv && source venv/bin/activate
pip install -r requirements-saved.txt
```

Create a `.env` file (never commit it) with the keys you need:

```bash
XAI_API_KEY=...          # for q1.py
OPENAI_API_KEY=...       # for app.py and the notebook
LANGCHAIN_API_KEY=...    # for LangSmith tracing in the notebook
```

Then:

```bash
export $(cat .env | xargs)
streamlit run q1.py      # YouTube summarizer
streamlit run q2.py      # Invoice generator
jupyter notebook ragFromScratch.ipynb
```

## What I learned

- How a RAG pipeline is put together: loading, chunking, embeddings, vector search and grounding the LLM in retrieved context
- Calling different LLM providers through the OpenAI-compatible API
- Building quick UIs for AI tools with Streamlit
- Keeping API keys out of code by using environment variables
