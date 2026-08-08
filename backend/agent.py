"""
Agent configuration.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load .env from project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

from .prompts import AGENT_SYSTEM_PROMPT
from .tools import build_tools
from .graph import build_graph


# ------------------------------------------------------------
# Create agent
# ------------------------------------------------------------

def create_codebase_agent(
    retriever,
    repository_path,
    api_key: str | None = None,
    model_name: str | None = None,
):
    """
    Create the Codebase RAG Agent.
    """

    api_key = (
        api_key
        or os.getenv("GROQ_API_KEY")
    )

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing."
        )

    model_name = (
        model_name
        or os.getenv(
            "GROQ_MODEL",
            "llama-3.3-70b-versatile",
        )
    )

    llm = ChatGroq(
        model=model_name,
        temperature=0,
        groq_api_key=api_key,
        max_retries=2,
    )

    tools = build_tools(
        retriever,
        repository_path,
    )

    llm_with_tools = llm.bind_tools(
        tools
    )

    graph = build_graph(
        llm_with_tools,
        tools,
        AGENT_SYSTEM_PROMPT,
    )

    return graph