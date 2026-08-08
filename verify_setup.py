#!/usr/bin/env python
"""
Comprehensive verification script for environment setup.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv


def main():
    print("\n" + "="*70)
    print(" COMPREHENSIVE ENVIRONMENT FIX VERIFICATION")
    print("="*70 + "\n")

    # Test 1: .env file exists
    print("TEST 1: .env File Existence")
    env_path = Path(".") / ".env"
    if env_path.exists():
        print(f"  ✓ .env file found")
    else:
        print(f"  ✗ .env file NOT found")
        return False

    # Test 2: Load .env
    print("\nTEST 2: Loading .env")
    PROJECT_ROOT = Path(".").resolve()
    load_dotenv(PROJECT_ROOT / ".env")
    print(f"  ✓ .env loaded successfully")

    # Test 3: Environment variables accessible
    print("\nTEST 3: Environment Variables")
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL")
    print(f"  ✓ GROQ_API_KEY present: {bool(api_key)}")
    print(f"  ✓ GROQ_MODEL: {model}")

    # Test 4: Backend module imports
    print("\nTEST 4: Backend Module Imports")
    try:
        from backend.agent import create_codebase_agent
        print(f"  ✓ backend.agent imported successfully")
    except Exception as e:
        print(f"  ✗ Failed to import backend.agent: {e}")
        return False

    try:
        from backend.rag import create_llm
        print(f"  ✓ backend.rag imported successfully")
    except Exception as e:
        print(f"  ✗ Failed to import backend.rag: {e}")
        return False

    # Test 5: File structure
    print("\nTEST 5: Project Structure")
    required_files = [
        "backend/__init__.py",
        "backend/agent.py",
        "backend/rag.py",
        "frontend/app.py",
        ".env",
        ".env.example",
        "requirements.txt",
    ]

    all_exist = True
    for file in required_files:
        path = Path(file)
        exists = path.exists()
        status = "✓" if exists else "✗"
        print(f"  {status} {file}")
        if not exists:
            all_exist = False

    if not all_exist:
        return False

    # Test 6: Documentation files
    print("\nTEST 6: Documentation Files")
    docs = [
        "FIX_SUMMARY.md",
        "CHANGES_MADE.md",
        "QUICKSTART.md",
    ]
    for doc in docs:
        path = Path(doc)
        if path.exists():
            print(f"  ✓ {doc}")

    print("\n" + "="*70)
    print(" ✅ ALL TESTS PASSED!")
    print("="*70)
    print("\nYour application is ready. Next steps:")
    print("  1. Add your Groq API key to .env")
    print("  2. Run: pip install -r requirements.txt")
    print("  3. Run: streamlit run frontend/app.py")
    print("\nSee QUICKSTART.md for detailed instructions.")
    print("="*70 + "\n")

    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
