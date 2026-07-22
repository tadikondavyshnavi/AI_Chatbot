from vector_store.faiss_manager import get_faiss_manager
from config.settings import settings
from utils.logger import app_logger

def search_similar_documents(query: str, top_k: int = None):
    """Searches for similar documents in the FAISS index."""
    if top_k is None:
        top_k = settings.TOP_K_RETRIEVAL
        
    manager = get_faiss_manager()
    if not manager.db:
        app_logger.warning("FAISS index is empty or not loaded.")
        return []
        
    results = manager.db.similarity_search_with_score(query, k=top_k)
    
    # Process results to return a list of dicts with doc and score
    processed_results = []
    for doc, score in results:
        processed_results.append({
            "content": doc.page_content,
            "metadata": doc.metadata,
            "score": score
        })
    return processed_results
