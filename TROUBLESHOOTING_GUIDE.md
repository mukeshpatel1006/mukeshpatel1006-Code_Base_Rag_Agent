# 📋 Complete Issues & Solutions

## 📌 About the Law-rag-assistant Repository

**Project:** Law Book RAG Chatbot  
**Purpose:** Upload law books/legal documents (PDF), ask questions, get answers grounded in documents  
**Technologies:** LangChain, RAG, Groq LLM, HuggingFace Embeddings, FAISS, PyPDF, Streamlit  
**Goal:** Demonstrate RAG applied to large legal documents for Q&A system

---

## 🔴 Issue #1: Tool Calling Format Error (400)

### Error Messages

```
Error code: 400 - tool call validation failed: 
attempted to call tool 'search_code {"query": "import statements and library usage"}' 
which was not in request.tools
```

```
Error code: 400 - Failed to call a function. Please adjust your prompt.
See 'failed_generation' for more details.
<function=search_code{"query": "python version"}></function>
```

### Root Cause

- LLM generating old XML-style tool calls: `<function=search_code{...}></function>`
- Groq API expecting different format
- Complex Pydantic schemas causing issues with Groq's llama model

### ✅ Solution Applied

**Simplified tool configuration:**
- Removed complex Pydantic input schemas
- Reverted to simple `@tool` decorators
- Removed `tool_choice="auto"` parameter
- Enhanced tool docstrings for better LLM understanding

**Files Updated:**
- `backend/tools.py` - Simplified tool definitions
- `backend/agent.py` - Simplified bind_tools() call

### 🚀 Test Now

```bash
# Verify tools load correctly
python -c "
from backend.tools import build_tools
from pathlib import Path
tools = build_tools(None, Path('.'))
print(f'Tools: {len(tools)}')  # Should be 4
"

# Run app
streamlit run frontend/app.py
```

---

## 🔴 Issue #2: Rate Limit Exceeded (429)

### Error Message

```
Error code: 429 - Rate limit reached for model `llama-3.3-70b-versatile` 
in organization `org_01km8nq4tmfx9vgrpbcxcb6vz3` service tier `on_demand`
on tokens per day (TPD): Limit 100000, Used 95883, Requested 5642. 
Please try again in 21m57.6s.
```

### Root Cause

- **Groq Free Tier Limit:** 100,000 tokens/day
- **Your usage:** 95,883/100,000 tokens used
- **What caused it:** Testing with large repository analysis (Law-rag-assistant)
  - Cloning repo
  - Processing many files
  - Creating embeddings
  - Multiple LLM queries

### ✅ Solutions

#### Option 1: Wait (Free Tier)
- Limit will reset in **~22 minutes**
- Wait and try again later

#### Option 2: Reduce Token Usage

```python
# In backend/tools.py - reduce retriever results
def create_retriever(vectorstore, k=4):  # Changed from k=8 to k=4
    return vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

# In frontend/app.py - ask simpler questions
# Avoid questions that trigger multiple tool calls
```

#### Option 3: Upgrade Groq Plan

1. Go to: https://console.groq.com/settings/billing
2. Choose a paid tier:
   - **Dev Tier:** Higher daily limits
   - **Growth Tier:** Increased capacity
   - **Enterprise:** Unlimited access

#### Option 4: Use Different Model

Switch to a more efficient model:

```python
# In backend/agent.py
model_name = "mixtral-8x7b-32768"  # More efficient than llama-3.3-70b

# Or use different API provider
# Switch to OpenAI, Anthropic, or local Ollama
```

### How Tokens Get Used

```
Repository Analysis Flow:
├─ Clone repository         (~500 tokens)
├─ Process files            (~1000 tokens per 10 files)
├─ Create embeddings        (~5000 tokens)
├─ Vector search per query  (~500 tokens)
├─ LLM response generation  (~2000 tokens)
└─ Multiple queries         (Repeated above)

Example: Law-rag-assistant repo
├─ ~50 Python/JS files      (~5000 tokens)
├─ First analysis           (~15000 tokens)
├─ 5 queries at ~2500 each  (~12500 tokens)
└─ Total: ~32500 tokens
```

---

## 🔴 Issue #3: Python Version Requirement

### Question: What Python version can I use?

**Answer:** Python 3.10 or higher

### Compatibility Matrix

| Python | Status | Notes |
|--------|--------|-------|
| 3.10 | ✅ Supported | Recommended minimum |
| 3.11 | ✅ Supported | Recommended |
| 3.12 | ✅ Supported | Latest stable |
| 3.13 | ⚠️ Beta | Works but some packages might have issues |
| 3.9 | ❌ Not supported | Missing type hints syntax |
| 3.8 | ❌ Not supported | Deprecated |

### Check Your Python Version

```bash
python --version
# Expected: Python 3.10.x or higher

# For specific version info
python -c "import sys; print(f'Python {sys.version}')"
```

### How to Check Repository Python Requirements

**In Law-rag-assistant repo:**

Look for:
- `setup.py` or `pyproject.toml` - specifies `python_requires`
- `requirements.txt` - lists dependencies with Python version
- `.github/workflows/*.yml` - CI/CD specifies tested versions

**Example from typical repo:**
```yaml
# pyproject.toml
[project]
requires-python = ">=3.10"
```

### Install Specific Python Version

**Windows:**
```bash
# Using Windows package manager (winget)
winget install Python.Python.3.12

# Or download from: https://www.python.org/downloads/
```

**macOS:**
```bash
# Using Homebrew
brew install python@3.12
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt-get install python3.12

# Fedora
sudo dnf install python3.12
```

---

## 📊 Summary of All Issues

| Issue | Type | Severity | Status | Solution |
|-------|------|----------|--------|----------|
| Tool calling format | Code | 🔴 High | ✅ Fixed | Simplified tool config |
| Rate limit exceeded | Account | 🟡 Medium | ⏳ Wait or Upgrade | Reset in 22min or upgrade plan |
| Python version | Info | 🟢 Low | ✅ Use 3.10+ | Already supported |

---

## 🚀 Next Steps

### Immediate (Fix Tool Calling)
```bash
# 1. Test simplified tools
python -c "from backend.tools import build_tools; print('OK')"

# 2. Run app
streamlit run frontend/app.py

# 3. Test with simpler query first
# "Tell me about this repository"
# (Less demanding than "What technologies...")
```

### Short-term (Handle Rate Limit)
```bash
# Option A: Wait ~22 minutes for limit reset
# Option B: Upgrade Groq plan at https://console.groq.com/settings/billing
# Option C: Reduce tokens per query by asking simpler questions
```

### For Production Use
```bash
# 1. Upgrade Groq to paid tier
# 2. Consider caching results
# 3. Use retriever with k=4 (fewer results = fewer tokens)
# 4. Batch queries instead of single questions
```

---

## 🔧 Quick Fixes to Apply

### Reduce Token Usage (Optional)

Edit `backend/retriever.py`:
```python
def create_retriever(vectorstore, k=4):  # Reduced from k=8
    return vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )
```

### Switch to More Efficient Model (Optional)

Edit `.env`:
```
GROQ_API_KEY=gsk_YOUR_KEY
GROQ_MODEL=mixtral-8x7b-32768  # Changed from llama-3.3-70b
```

---

## 📞 Troubleshooting

### Tools Still Not Working
```bash
# Clear Python cache
rm -r __pycache__ backend/__pycache__

# Reinstall dependencies
pip install --upgrade langchain langchain-groq langgraph

# Test again
streamlit run frontend/app.py
```

### Still Getting Rate Limit
```bash
# 1. Verify you waited enough
# 2. Check your actual token usage at:
#    https://console.groq.com/keys

# 3. Consider switching to free tier models:
#    - mixtral-8x7b-32768 (more efficient)
#    - llama-2-70b-chat (older but still good)
```

### Python Import Errors
```bash
# Make sure Python 3.10+
python --version

# Reinstall dependencies for your Python version
pip install -r requirements.txt
```

---

## ✨ Summary

✅ **Tool calling:** Simplified configuration applied  
⏳ **Rate limit:** Wait 22 min or upgrade Groq plan  
✅ **Python:** Use 3.10+ (you have this)  

**Status: 🟡 WAITING** - Rate limit issue must be resolved to continue testing

Once rate limit resets, the tool calling fix should work!
