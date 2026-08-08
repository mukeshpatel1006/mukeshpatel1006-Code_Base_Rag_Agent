from backend.rag import format_documents
from langchain_core.documents import Document


def test_format_documents():

    documents = [
        Document(
            page_content="def login(): pass",
            metadata={
                "file": "auth.py",
                "start_line": 10,
                "end_line": 10,
            },
        )
    ]

    result = format_documents(
        documents
    )

    assert "auth.py" in result
    assert "10-10" in result
    assert "def login()" in result