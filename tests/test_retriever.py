from langchain_core.documents import Document

from backend.embeddings import get_embeddings
from backend.vectorstore import create_vectorstore
from backend.retriever import (
    create_retriever,
)


def test_retriever():

    documents = [
        Document(
            page_content=(
                "Python authentication "
                "uses JWT tokens."
            ),
            metadata={
                "file": "auth.py"
            },
        ),
        Document(
            page_content=(
                "The application connects "
                "to MySQL."
            ),
            metadata={
                "file": "database.py"
            },
        ),
    ]

    vectorstore = create_vectorstore(
        documents
    )

    retriever = create_retriever(
        vectorstore,
        k=1,
    )

    results = retriever.invoke(
        "How does authentication work?"
    )

    assert len(results) == 1