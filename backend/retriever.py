"""
Code retrieval logic.
"""


# ------------------------------------------------------------
# Create retriever
# ------------------------------------------------------------

def create_retriever(
    vectorstore,
    k: int = 8,
):
    """
    Create a similarity retriever.
    """

    return vectorstore.as_retriever(
        search_kwargs={
            "k": k,
        }
    )


# ------------------------------------------------------------
# Retrieve relevant code
# ------------------------------------------------------------

def retrieve_code(
    retriever,
    query: str,
    k: int | None = None,
):
    """
    Retrieve relevant code chunks.
    """

    if k is not None:
        return retriever.vectorstore.similarity_search(
            query,
            k=k,
        )

    return retriever.invoke(query)