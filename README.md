# 🤖 Codebase RAG Agent

An AI-powered codebase assistant built using:

- LangChain
- LangGraph
- RAG
- Groq
- HuggingFace Embeddings
- FAISS
- GitPython
- Streamlit

## 🚀 Features

- Analyze public GitHub repositories
- Index source code
- Semantic code search
- Ask questions about a codebase
- Explain functions and files
- Inspect repository structure
- Read specific file sections
- Agentic tool selection
- File-level source references
- Streamlit interface

## 🏗️ Architecture

```text
GitHub Repository
        ↓
Repository Loader
        ↓
Code File Extraction
        ↓
Code Chunking
        ↓
HuggingFace Embeddings
        ↓
FAISS Vector Store
        ↓
Retriever
        ↓
LangGraph Agent
        ↓
Repository Tools
        ↓
Groq LLM
        ↓
Answer + Sources