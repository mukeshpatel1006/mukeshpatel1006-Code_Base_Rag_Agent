# 🚀 Quick Start Guide - After Environment Fix

## Step 1: Get Your Groq API Key ⚙️

1. Go to: https://console.groq.com/keys
2. **Revoke the exposed key** (starting with `gsk_hQFq0waxOw9Jq...`)
3. **Generate a new API key**
4. Copy the new key (you'll use it in Step 2)

---

## Step 2: Update Your `.env` File 📝

Edit `.env` in your project root:

```
# Groq API Configuration
GROQ_API_KEY=gsk_YOUR_NEW_KEY_HERE
GROQ_MODEL=llama-3.3-70b-versatile
```

Replace `gsk_YOUR_NEW_KEY_HERE` with your actual new Groq API key.

---

## Step 3: Install Dependencies 📦

```bash
cd c:\Users\Mukesh Patel\Desktop\code-base-rag-Agent

pip install -r requirements.txt
```

---

## Step 4: Verify Environment Loading ✅

```bash
python -c "from dotenv import load_dotenv; import os; from pathlib import Path; load_dotenv(Path('.').resolve() / '.env'); print('API Key Loaded:', bool(os.getenv('GROQ_API_KEY')))"
```

You should see:
```
API Key Loaded: True
```

---

## Step 5: Test Agent Imports 🧪

```bash
python -c "from backend.agent import create_codebase_agent; print('✓ Agent module ready')"
```

---

## Step 6: Run Your Application 🎯

### Option A: Streamlit UI
```bash
streamlit run frontend/app.py
```

### Option B: Python CLI
```bash
python run.py
```

---

## Troubleshooting 🔧

### "GROQ_API_KEY is missing"
```bash
# Check if .env exists in project root
ls -la .env

# Check if .env has the key
cat .env

# Test loading
python -c "from dotenv import load_dotenv; import os; load_dotenv('./.env'); print(os.getenv('GROQ_API_KEY'))"
```

### "ModuleNotFoundError: No module named 'python_dotenv'"
```bash
pip install python-dotenv
```

### "ModuleNotFoundError: No module named 'langchain_groq'"
```bash
pip install -r requirements.txt
```

### Still having issues?
1. Make sure `.env` is in the project root (not in `backend/` or `frontend/`)
2. Make sure `.env` has no quotes around values:
   ```
   ✓ GROQ_API_KEY=gsk_...
   ✗ GROQ_API_KEY="gsk_..."
   ```
3. Restart your terminal or Python session
4. Check that `python-dotenv` is installed: `pip show python-dotenv`

---

## File Locations (Reference)

```
c:\Users\Mukesh Patel\Desktop\code-base-rag-Agent/
│
├── .env                    ← Your secrets (NOT in git)
├── .env.example            ← Template (safe to share)
├── .gitignore              ← Prevents .env upload
│
├── backend/
│   ├── agent.py            ← ✓ Now loads .env
│   └── rag.py              ← ✓ Now loads .env
│
└── frontend/
    └── app.py
```

---

## Security Checklist ✓

- [ ] Revoked exposed Groq API key
- [ ] Generated new Groq API key
- [ ] Added new key to `.env` (not in code)
- [ ] `.env` is in `.gitignore`
- [ ] `.env.example` is shared (not `.env`)
- [ ] Never commit `.env` to GitHub
- [ ] Never paste API keys in conversations/issues

---

## What Changed 📋

1. ✅ `backend/agent.py` - Now loads `.env` from project root
2. ✅ `backend/rag.py` - Now loads `.env` and uses `os.getenv()`
3. ✅ `.env` - Updated to template format
4. ✅ `.env.example` - Created for sharing safely
5. ✅ Tests - All pass ✓

---

## Environment Loading Flow

```
.env (your secrets)
  ↓
load_dotenv() (in agent.py and rag.py)
  ↓
os.environ (Python environment)
  ↓
os.getenv("GROQ_API_KEY")
  ↓
ChatGroq(groq_api_key=...)
  ↓
Connected! ✓
```

---

## Next Steps

1. ✅ Update `.env` with new API key
2. ✅ Run verification test
3. ✅ Start your application
4. ✅ Build your RAG agent features

Good to go! 🚀
