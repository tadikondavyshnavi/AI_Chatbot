from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from utils.logger import app_logger

def load_document(file_path: str):
    """Loads a document and returns its contents."""
    app_logger.info(f"Loading document: {file_path}")
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
    elif file_path.endswith(".docx"):
        loader = Docx2txtLoader(file_path)
    elif file_path.endswith(".txt"):
        loader = TextLoader(file_path, encoding="utf-8")
    else:
        app_logger.error(f"Unsupported file type: {file_path}")
        raise ValueError(f"Unsupported file type for {file_path}")
    
    return loader.load()
