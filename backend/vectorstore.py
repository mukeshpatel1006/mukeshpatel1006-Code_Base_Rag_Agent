"""
FAISS vector database management.
"""

from pathlib import Path

from langchain_community.vectorstores import FAISS

from .embeddings import get_embeddings


# ------------------------------------------------------------
# Create vector store
# ------------------------------------------------------------

def create_vectorstore(documents):
    """
    Create a FAISS vector store from code chunks.
    """

    if not documents:
        raise ValueError(
            "No code documents were found."
        )

    embeddings = get_embeddings()

    vectorstore = FAISS.from_documents(
        documents,
        embeddings,
    )

    return vectorstore


# ------------------------------------------------------------
# Save vector store
# ------------------------------------------------------------

def save_vectorstore(
    vectorstore,
    path: str = "data/vectorstore",
):
    """
    Save FAISS vector store locally.
    """

    Path(path).mkdir(
        parents=True,
        exist_ok=True,
    )

    vectorstore.save_local(path)


# ------------------------------------------------------------
# Load vector store
# ------------------------------------------------------------

def load_vectorstore(
    path: str = "data/vectorstore",
):
    """
    Load a previously saved FAISS vector store.

    Only load vector stores created by this application.
    """

    embeddings = get_embeddings()

    return FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True,
    )