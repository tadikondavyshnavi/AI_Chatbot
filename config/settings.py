import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    """Application settings and configuration constants."""
    
    # App Config
    APP_NAME = os.getenv("APP_NAME", "AI Support Automation")
    DEBUG_MODE = os.getenv("DEBUG_MODE", "True").lower() in ("true", "1", "yes")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DB_PATH = os.path.join(BASE_DIR, os.getenv("DB_PATH", "database_files/customer_support.db"))
    UPLOAD_FOLDER = os.path.join(BASE_DIR, os.getenv("UPLOAD_FOLDER", "data/uploaded_documents"))
    VECTOR_DB_PATH = os.path.join(BASE_DIR, os.getenv("VECTOR_DB_PATH", "data/vector_db"))
    LOGS_DIR = os.path.join(BASE_DIR, "logs")
    
    # LLM Settings
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "llama-3.1-8b-instant")
    
    # RAG Settings
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    TOP_K_RETRIEVAL = 4
    
    # Embeddings
    EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

    @classmethod
    def ensure_directories(cls):
        """Ensure all required directories exist."""
        directories = [
            cls.UPLOAD_FOLDER,
            cls.VECTOR_DB_PATH,
            cls.LOGS_DIR,
            os.path.dirname(cls.DB_PATH)
        ]
        for directory in directories:
            os.makedirs(directory, exist_ok=True)

# Initialize settings and ensure directories exist
settings = Settings()
Settings.ensure_directories()
