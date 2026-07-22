from langchain_text_splitters import RecursiveCharacterTextSplitter
from config.settings import settings

def chunk_text(documents):
    """
    Splits a list of Document objects into smaller chunks based on the configured chunk size and overlap.
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        length_function=len
    )
    
    chunked_docs = text_splitter.split_documents(documents)
    return chunked_docs
