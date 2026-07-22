def generate_citations(retrieved_docs: list[dict]) -> list[str]:
    """Extracts unique source citations from retrieved documents."""
    citations = set()
    for doc in retrieved_docs:
        filename = doc["metadata"].get("filename")
        if filename:
            citations.add(filename)
    return list(citations)
