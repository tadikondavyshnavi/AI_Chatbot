from config.settings import settings

def get_db_url() -> str:
    """Returns the SQLAlchemy database URL."""
    return f"sqlite:///{settings.DB_PATH}"

def get_llm_config() -> dict:
    """Returns LLM configuration dictionary."""
    return {
        "api_key": settings.GROQ_API_KEY,
        "model": settings.DEFAULT_MODEL,
        "temperature": 0.7,
        "max_tokens": 2048,
    }

def get_rag_config() -> dict:
    """Returns RAG configuration dictionary."""
    return {
        "chunk_size": settings.CHUNK_SIZE,
        "chunk_overlap": settings.CHUNK_OVERLAP,
        "top_k": settings.TOP_K_RETRIEVAL,
        "embedding_model": settings.EMBEDDING_MODEL_NAME
    }
