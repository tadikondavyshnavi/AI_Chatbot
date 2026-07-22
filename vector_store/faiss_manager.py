import os
from langchain_community.vectorstores import FAISS
from embeddings.embedding_model import get_embedding_model
from config.settings import settings
from utils.logger import app_logger

class FAISSManager:
    def __init__(self):
        self.embedding_model = get_embedding_model()
        self.vector_db_path = settings.VECTOR_DB_PATH
        self.index_name = "customer_support_index"
        self.db = None
        self._load_or_create()

    def _load_or_create(self):
        index_path = os.path.join(self.vector_db_path, f"{self.index_name}.faiss")
        if os.path.exists(index_path):
            try:
                self.db = FAISS.load_local(self.vector_db_path, self.embedding_model, self.index_name, allow_dangerous_deserialization=True)
                app_logger.info("Loaded existing FAISS index.")
            except Exception as e:
                app_logger.error(f"Error loading FAISS index: {e}")
                self._create_empty()
        else:
            self._create_empty()

    def _create_empty(self):
        """Creates an empty FAISS index."""
        try:
            # Create a dummy index and save it
            self.db = FAISS.from_texts(["Init"], self.embedding_model)
            self.save_index()
            app_logger.info("Created new empty FAISS index.")
        except Exception as e:
            app_logger.error(f"Failed to create empty FAISS index: {e}")

    def save_index(self):
        if self.db:
            self.db.save_local(self.vector_db_path, self.index_name)

    def add_documents(self, documents):
        if not self.db:
            self.db = FAISS.from_documents(documents, self.embedding_model)
        else:
            self.db.add_documents(documents)
        self.save_index()
        app_logger.info(f"Added {len(documents)} documents to FAISS index.")

def get_faiss_manager():
    return FAISSManager()
