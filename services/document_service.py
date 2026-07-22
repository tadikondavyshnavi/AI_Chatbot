from database.database import SessionLocal
from database.crud import get_all_documents, delete_document
from knowledge_base.upload_documents import process_and_upload_document
from utils.file_utils import delete_file

class DocumentService:
    @staticmethod
    def upload_document(file_path: str):
        return process_and_upload_document(file_path)

    @staticmethod
    def get_all_documents():
        db = SessionLocal()
        try:
            return get_all_documents(db)
        finally:
            db.close()

    @staticmethod
    def delete_document(doc_id: int):
        db = SessionLocal()
        try:
            doc = delete_document(db, doc_id)
            if doc:
                delete_file(doc.file_path)
                return True
            return False
        finally:
            db.close()
