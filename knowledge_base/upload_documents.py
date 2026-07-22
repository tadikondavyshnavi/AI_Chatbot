import os
from knowledge_base.document_loader import load_document
from knowledge_base.text_cleaner import clean_text
from knowledge_base.text_chunker import chunk_text
from knowledge_base.metadata import extract_metadata
from vector_store.vector_loader import load_documents_into_vector_store
from database.database import SessionLocal
from database.crud import create_document
from utils.logger import app_logger

def process_and_upload_document(file_path: str):
    """Orchestrates the document upload, processing, and vector indexing."""
    try:
        app_logger.info(f"Processing document: {file_path}")
        
        # 1. Load Document
        documents = load_document(file_path)
        
        # 2. Clean and Add Metadata
        metadata = extract_metadata(file_path)
        for doc in documents:
            doc.page_content = clean_text(doc.page_content)
            doc.metadata.update(metadata)
            
        # 3. Chunk Text
        chunks = chunk_text(documents)
        chunk_count = len(chunks)
        
        # 4. Load into Vector Store
        load_documents_into_vector_store(chunks)
        
        # 5. Save to Database
        db = SessionLocal()
        create_document(
            db=db,
            filename=metadata["filename"],
            file_type=metadata["file_type"],
            file_path=file_path,
            chunk_count=chunk_count
        )
        db.close()
        
        app_logger.info(f"Successfully processed and indexed document: {metadata['filename']} ({chunk_count} chunks)")
        return True, f"Successfully processed {metadata['filename']} into {chunk_count} chunks."
    
    except Exception as e:
        app_logger.error(f"Failed to process document {file_path}: {e}")
        return False, str(e)
