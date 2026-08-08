"""
Basic Codebase RAG pipeline.

This module is useful for:
- testing retrieval
- comparing basic RAG with agentic RAG
- interview demonstrations
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

from .prompts import RAG_PROMPT

# Load .env from project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")


# ------------------------------------------------------------
# Create Groq LLM
# ------------------------------------------------------------

def create_llm(
    api_key: str | None = None,
    model_name: str | None = None,
):
    """
    Create Groq chat model.
    """

    api_key = (
        api_key
        or os.getenv("GROQ_API_KEY")
    )

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Check the .env file."
        )

    model_name = (
        model_name
        or os.getenv(
            "GROQ_MODEL",
            "llama-3.3-70b-versatile",
        )
    )

    return ChatGroq(
        model=model_name,
        temperature=0,
        groq_api_key=api_key,
        max_retries=2,
    )


# ------------------------------------------------------------
# Format retrieved documents
# ------------------------------------------------------------

def format_documents(documents) -> str:
    """
    Convert retrieved documents into prompt context.
    """

    formatted = []

    for index, document in enumerate(
        documents,
        start=1,
    ):

        metadata = document.metadata

        file_name = metadata.get(
            "file",
            "unknown",
        )

        start_line = metadata.get(
            "start_line",
            "?",
        )

        end_line = metadata.get(
            "end_line",
            "?",
        )

        formatted.append(
            f"""
SOURCE {index}
File: {file_name}
Lines: {start_line}-{end_line}

```text
{document.page_content}
```
"""
        )

    return "\n".join(formatted)
