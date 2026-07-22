from embeddings.embedding_model import get_embedding_model

def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """Generates embeddings for a list of texts."""
    model = get_embedding_model()
    return model.embed_documents(texts)

def generate_query_embedding(query: str) -> list[float]:
    """Generates an embedding for a single query."""
    model = get_embedding_model()
    return model.embed_query(query)
