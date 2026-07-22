from vector_store.similarity_search import search_similar_documents

def retrieve_context(query: str, top_k: int = None) -> list[dict]:
    """Retrieves relevant documents for a query."""
    return search_similar_documents(query, top_k)
