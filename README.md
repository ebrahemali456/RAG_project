# RAG vs No-RAG using Ollama + FAISS

This project demonstrates the difference between **Retrieval-Augmented Generation (RAG)** and a **plain LLM (No-RAG)** when answering questions from a custom PDF knowledge base.

The system loads PDF files, splits them into chunks, generates embeddings, stores them in a FAISS index, and compares answers generated **with** and **without** retrieval.

---

## Features

- Load and parse multiple PDF files
- Chunk large documents with overlap
- Generate embeddings using Ollama
- Store and search embeddings using FAISS (cosine similarity)
- Compare:
  - RAG-based answers
  - Direct LLM answers (No-RAG)
- Simple interactive UI built with Gradio

---

## How It Works

### 1. Document Processing
- PDF files are loaded from the `data/` directory
- Text is extracted page by page
- Each document is split into overlapping chunks

### 2. Embeddings
- Each text chunk is converted into a vector embedding
- Embeddings are normalized and indexed using FAISS

### 3. Retrieval (RAG)
- The user question is embedded
- Top-k relevant chunks are retrieved from FAISS
- The LLM is prompted **only using the retrieved context**

### 4. No-RAG Baseline
- The same question is sent directly to the LLM
- No external context is provided

---

## Interface

The Gradio interface allows you to:
- Enter a question
- View:
  - RAG Answer
  - No-RAG Answer
- Compare accuracy and grounding


