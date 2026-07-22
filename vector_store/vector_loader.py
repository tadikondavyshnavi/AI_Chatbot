from vector_store.faiss_manager import get_faiss_manager

def load_documents_into_vector_store(documents):
    """Loads a list of documents into the FAISS vector store."""
    manager = get_faiss_manager()
    manager.add_documents(documents)
