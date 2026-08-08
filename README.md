# 🤖 Codebase RAG Agent

An AI-powered **Codebase RAG Agent** that analyzes GitHub repositories and answers questions about their source code using **LangChain, LangGraph, RAG, FAISS, Hugging Face Embeddings, Groq, and Streamlit**.

## 🚀 Live Demo

👉 **[Try the Codebase RAG Agent](https://mukeshpatel1006-codebaseragagentgit-fzd2llzvefz8s7vseyoole.streamlit.app/)**

The application is deployed using **Streamlit Community Cloud**.

### How to use the demo

1. Open the live demo.
2. Enter a public GitHub repository URL.
3. Click **Analyze Repository**.
4. Wait for the repository to be indexed.
5. Ask questions about the codebase.
6. The RAG Agent retrieves relevant code and generates an answer using the Groq LLM.

### Example

```text
GitHub Repository URL
        ↓
Repository Analysis
        ↓
Code Chunking
        ↓
Embeddings
        ↓
FAISS Vector Store
        ↓
Retriever
        ↓
LangGraph Agent
        ↓
Groq LLM
        ↓
AI Answer
```
## 🔗 Project Links

* **Live Demo:** https://mukeshpatel1006-codebaseragagentgit-fzd2llzvefz8s7vseyoole.streamlit.app/
* **GitHub Repository:** https://github.com/mukeshpatel1006/mukeshpatel1006-Code_Base_Rag_Agent
---

## 🚀 Features

* 🔗 Analyze public GitHub repositories
* 📂 Load source-code files automatically
* ✂️ Split source code into chunks
* 🧠 Generate semantic embeddings
* 🔎 Semantic code search using FAISS
* 🤖 LangGraph-based AI Agent
* 🔧 Agent tool calling
* 📄 Find specific files
* 🌳 View repository structure
* 📖 Read specific sections of files
* 💬 Ask natural-language questions about the codebase
* 🔥 Groq LLM for answer generation
* 🖥️ Streamlit web interface

---

# 🏗️ Project Architecture

```text
code-base-rag-Agent/
│
├── backend/
│   ├── __init__.py
│   ├── loader.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   ├── prompts.py
│   ├── rag.py
│   ├── tools.py
│   ├── agent.py
│   └── graph.py
│
├── frontend/
│   └── app.py
│
├── data/
│   ├── repositories/
│   └── vectorstore/
│
├── tests/
│   ├── __init__.py
│   ├── test_loader.py
│   ├── test_rag.py
│   └── test_retriever.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── run.py
```

> **Important:** `.env` contains secret API keys and must never be uploaded to GitHub.

---

# 📁 File Description

| File                     | Purpose                                    |
| ------------------------ | ------------------------------------------ |
| `backend/loader.py`      | Clones and loads GitHub repositories       |
| `backend/embeddings.py`  | Creates embeddings for source code         |
| `backend/vectorstore.py` | Creates and manages the FAISS vector store |
| `backend/retriever.py`   | Retrieves relevant code chunks             |
| `backend/prompts.py`     | Contains prompts used by the LLM           |
| `backend/rag.py`         | Implements the RAG pipeline                |
| `backend/tools.py`       | Defines tools used by the agent            |
| `backend/agent.py`       | Creates the AI agent                       |
| `backend/graph.py`       | Defines the LangGraph workflow             |
| `frontend/app.py`        | Streamlit user interface                   |
| `run.py`                 | Application entry point                    |
| `tests/`                 | Unit tests                                 |
| `requirements.txt`       | Python dependencies                        |
| `.env`                   | Local environment variables                |
| `.env.example`           | Example environment configuration          |
| `.gitignore`             | Files excluded from Git                    |
| `README.md`              | Project documentation                      |

---

# 🔄 System Workflow

```text
                 GitHub Repository URL
                          │
                          ▼
                    Repository Loader
                          │
                          ▼
                     Source Files
                          │
                          ▼
                     Code Chunking
                          │
                          ▼
                  Hugging Face Embeddings
                          │
                          ▼
                       FAISS
                   Vector Database
                          │
                          ▼
                      Retriever
                          │
                          ▼
                    LangGraph Agent
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
        Code Search   File Search   Repository
                                   Structure
             │            │            │
             └────────────┼────────────┘
                          │
                          ▼
                   Relevant Context
                          │
                          ▼
                       Groq LLM
                          │
                          ▼
                    Final Answer
                          │
                          ▼
                    Streamlit UI
```

---

# 🧠 How RAG Works

RAG stands for:

```text
Retrieval-Augmented Generation
```

Instead of sending the entire repository directly to the LLM, the application first retrieves the most relevant code.

```text
User Question
      │
      ▼
Semantic Search
      │
      ▼
Relevant Code Chunks
      │
      ▼
LLM Context
      │
      ▼
Groq LLM
      │
      ▼
Final Answer
```

This helps the agent answer questions using the actual repository context.

---

# 🤖 Agent Tools

The LangGraph agent has four main tools.

## 1. 🔎 Code Search

Searches the repository for semantically relevant code.

Example:

```text
How does authentication work?
```

The agent searches for relevant authentication-related code.

---

## 2. 📄 File Search

Finds a specific file in the repository.

Example:

```text
Find the authentication.py file.
```

---

## 3. 🌳 Repository Structure

Returns the repository's directory and file structure.

Example:

```text
Explain the structure of this project.
```

---

## 4. 📖 File Section Reader

Reads a specific section of a file using line numbers.

Example:

```text
Explain lines 50 to 100 of backend/agent.py.
```

---

# 🛠️ Technology Stack

```text
Python
LangChain
LangGraph
RAG
Groq
FAISS
Hugging Face Embeddings
Sentence Transformers
Streamlit
GitPython
```

---

# 📥 Supported Source Files

The loader can be configured to process common source-code formats such as:

```text
Python
JavaScript
TypeScript
Java
C
C++
Go
Rust
PHP
Ruby
Swift
Kotlin
SQL
HTML
CSS
Markdown
JSON
YAML
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/mukeshpatel1006/mukeshpatel1006-Code_Base_Rag_Agent.git
```

Go into the project:

```bash
cd mukeshpatel1006-Code_Base_Rag_Agent
```

---

# 🐍 Create Virtual Environment

Recommended Python version:

```text
Python 3.12
```

Create the environment:

```bash
python -m venv myenv312
```

Activate it on Windows PowerShell:

```powershell
.\myenv312\Scripts\Activate.ps1
```

After activation you should see:

```text
(myenv312)
```

---

# 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a local `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Do not upload `.env` to GitHub.

The `.env.example` file can contain:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

# 🚫 .gitignore

The project should ignore:

```gitignore
.env
.env.*
!.env.example

venv/
.venv/
myenv/
myenv312/

__pycache__/
*.pyc

data/repositories/
data/vectorstore/

.vscode/
.idea/
```

---

# ▶️ Run the Application

Activate the virtual environment:

```powershell
.\myenv312\Scripts\Activate.ps1
```

Run Streamlit:

```powershell
streamlit run frontend/app.py
```

The application normally opens at:

```text
http://localhost:8501
```

---

# 💻 How to Use

## Step 1

Open the Streamlit application.

## Step 2

Enter a public GitHub repository URL.

Example:

```text
https://github.com/username/project
```

## Step 3

Click:

```text
Analyze Repository
```

The system performs:

```text
Clone Repository
      ↓
Find Source Files
      ↓
Load Code
      ↓
Split Code
      ↓
Create Embeddings
      ↓
Create FAISS Vector Store
      ↓
Create Retriever
      ↓
Create Agent
```

## Step 4

Ask questions about the repository.

---

# 💬 Example Questions

### General

```text
What is this project about?
```

```text
What technologies are used in this project?
```

```text
Explain the complete architecture.
```

### Code Understanding

```text
How does authentication work?
```

```text
How is the database connection implemented?
```

```text
Find the function responsible for user registration.
```

```text
Explain the main class in this project.
```

### Workflow Analysis

```text
Trace the request flow from frontend to backend.
```

```text
Explain how data flows through the application.
```

```text
How does the application process a user request?
```

### RAG Analysis

```text
Which files implement the RAG pipeline?
```

```text
How are embeddings generated?
```

```text
How does the retriever find relevant documents?
```

### Debugging

```text
Find potential problems in the authentication code.
```

```text
Which part of the code could cause a database connection error?
```

```text
Are there any obvious security issues in this repository?
```

---

# 🔄 Example Agent Flow

Suppose the user asks:

```text
How does authentication work?
```

The agent can perform:

```text
User Question
      │
      ▼
LangGraph Agent
      │
      ▼
search_code()
      │
      ▼
Relevant Authentication Code
      │
      ▼
read_file_section()
      │
      ▼
Additional Source Context
      │
      ▼
Groq LLM
      │
      ▼
Grounded Explanation
```

---

# 🧩 Why LangGraph?

LangGraph is used to manage the agent workflow.

The agent can decide when it needs a tool.

```text
User Question
      │
      ▼
    Agent
      │
      ├── Need code search?
      │       ↓
      │   search_code()
      │
      ├── Need file?
      │       ↓
      │   find_file()
      │
      ├── Need structure?
      │       ↓
      │   get_repository_structure()
      │
      └── Need exact code?
              ↓
        read_file_section()
              │
              ▼
          Final Answer
```

---

# 🔎 Why FAISS?

FAISS is used for vector similarity search.

Traditional search:

```text
Exact keyword
      ↓
Matching text
```

RAG search:

```text
User meaning
      ↓
Embedding
      ↓
Vector similarity
      ↓
Relevant code
```

This allows the system to find conceptually related code even when the exact words are different.

---

# 🔥 Why Groq?

Groq provides the LLM used to generate the final response.

The general flow is:

```text
User Question
      +
Retrieved Code
      ↓
Groq LLM
      ↓
Final Response
```

---

# 🔗 Why LangChain?

LangChain provides the components used to build the RAG and agent system.

It is used for:

```text
Document Processing
Embeddings
Retrievers
Prompts
Tools
LLM Integration
RAG Pipeline
```

---

# 🖥️ Why Streamlit?

Streamlit provides the web interface.

The user can:

```text
Enter GitHub URL
        ↓
Analyze Repository
        ↓
Ask Question
        ↓
View AI Answer
```

without building a separate frontend framework.

---

# 🧪 Testing

Run tests using:

```bash
pytest
```

Specific tests:

```bash
pytest tests/test_loader.py
```

```bash
pytest tests/test_rag.py
```

```bash
pytest tests/test_retriever.py
```

---

# 🔐 Security

The application should never execute arbitrary code from a cloned repository.

The repository is treated as **data for analysis**, not as executable application code.

Never commit:

```text
.env
API Keys
Passwords
Tokens
Private credentials
```

Use environment variables for secrets.

---

# ☁️ Streamlit Deployment

The project can be deployed using Streamlit Community Cloud.

Basic workflow:

```text
GitHub Repository
       ↓
Streamlit Community Cloud
       ↓
Select frontend/app.py
       ↓
Add GROQ_API_KEY in Secrets
       ↓
Deploy
```

For deployment, do not upload `.env`.

Instead, add the secret through Streamlit's application settings.

Example secret:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

---

# 📂 Data Flow

```text
GitHub Repository
        ↓
Local Repository
        ↓
Source Code Files
        ↓
Documents
        ↓
Chunks
        ↓
Embeddings
        ↓
FAISS Vector Store
        ↓
Retriever
        ↓
Agent
        ↓
Groq
        ↓
Answer
```

---

# 🎯 Main Objective

The main objective of this project is to build an AI system that can understand a software repository and allow developers to interact with the codebase using natural language.

Instead of manually searching through hundreds of files, a developer can ask:

```text
Where is authentication implemented?
```

```text
How does the API request flow work?
```

```text
Which file handles database operations?
```

```text
Explain this function.
```

and receive an answer based on the repository's source code.

---

# 💼 Interview Explanation

### Short Version

> I built a Codebase RAG Agent using LangChain, LangGraph, FAISS, Groq, Hugging Face embeddings, and Streamlit. The system accepts a public GitHub repository, loads and chunks its source code, generates embeddings, and stores them in FAISS. When a user asks a question, the LangGraph agent uses tools such as semantic code search, file search, repository structure, and file-section reading to retrieve relevant code. The retrieved context is then provided to the Groq LLM to generate a grounded answer.

### One-Line Explanation

> **An agentic RAG system that understands GitHub repositories and answers developer questions using semantic code retrieval and tool calling.**

---

# 🚀 Future Improvements

Possible future extensions:

```text
YouTube RAG
PDF RAG
Multiple Repository Analysis
GitHub Issue Analysis
Pull Request Analysis
Code Summarization
Automatic Bug Detection
Security Analysis
Code Documentation Generation
Test Case Generation
Code Dependency Graph
Multi-Agent Code Review
```

---

# 📌 Future Architecture

```text
                 Multi-Source RAG Agent
                         │
          ┌──────────────┼──────────────┐
          ▼              ▼              ▼
       GitHub          PDF          YouTube
          │              │              │
          └──────────────┼──────────────┘
                         ▼
                    Chunking
                         ↓
                    Embeddings
                         ↓
                       FAISS
                         ↓
                  LangGraph Agent
                         ↓
                       Tools
                         ↓
                      Groq LLM
                         ↓
                    Final Answer
```

---

# 👨‍💻 Author

**Mukesh Patel**

B.Tech Computer Science and Engineering

Interested in:

```text
Data Science
Machine Learning
Generative AI
Agentic AI
RAG
Computer Vision
Deep Learning
```

---

# ⭐ Project Summary

```text
Codebase RAG Agent
        │
        ├── LangChain
        ├── LangGraph
        ├── RAG
        ├── FAISS
        ├── Hugging Face
        ├── Groq
        └── Streamlit
```

**GitHub Repository:**

https://github.com/mukeshpatel1006/mukeshpatel1006-Code_Base_Rag_Agent
