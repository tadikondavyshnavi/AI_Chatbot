from langchain_huggingface import HuggingFaceEmbeddings
from config.settings import settings
from utils.logger import app_logger

class EmbeddingModel:
    """Singleton class to manage the embedding model to avoid reloading it."""
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            app_logger.info(f"Initializing embedding model: {settings.EMBEDDING_MODEL_NAME}")
            try:
                cls._instance = HuggingFaceEmbeddings(
                    model_name=settings.EMBEDDING_MODEL_NAME,
                    model_kwargs={'device': 'cpu'},
                    encode_kwargs={'normalize_embeddings': True}
                )
                app_logger.info("Embedding model loaded successfully.")
            except Exception as e:
                app_logger.error(f"Failed to load embedding model: {e}")
                raise e
        return cls._instance

def get_embedding_model():
    return EmbeddingModel.get_instance()
