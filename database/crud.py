from sqlalchemy.orm import Session
from models.chat import Chat
from models.message import Message
from models.document import Document
from models.analytics import AnalyticsEvent
import uuid

# --- Chat Operations ---
def create_chat(db: Session, title: str = "New Conversation") -> Chat:
    session_id = str(uuid.uuid4())
    db_chat = Chat(session_id=session_id, title=title)
    db.add(db_chat)
    db.commit()
    db.refresh(db_chat)
    return db_chat

def get_chat_by_session_id(db: Session, session_id: str) -> Chat:
    return db.query(Chat).filter(Chat.session_id == session_id).first()

def get_all_chats(db: Session, limit: int = 50):
    return db.query(Chat).order_by(Chat.created_at.desc()).limit(limit).all()

# --- Message Operations ---
def add_message(db: Session, session_id: str, role: str, content: str, 
                intent: str = None, sentiment: str = None, confidence_score: float = None) -> Message:
    db_message = Message(
        session_id=session_id,
        role=role,
        content=content,
        intent=intent,
        sentiment=sentiment,
        confidence_score=confidence_score
    )
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

def get_messages_by_session(db: Session, session_id: str):
    return db.query(Message).filter(Message.session_id == session_id).order_by(Message.id.asc()).all()

# --- Document Operations ---
def create_document(db: Session, filename: str, file_type: str, file_path: str, chunk_count: int = 0) -> Document:
    db_doc = Document(
        filename=filename,
        file_type=file_type,
        file_path=file_path,
        chunk_count=chunk_count
    )
    db.add(db_doc)
    db.commit()
    db.refresh(db_doc)
    return db_doc

def get_all_documents(db: Session):
    return db.query(Document).order_by(Document.created_at.desc()).all()

def delete_document(db: Session, doc_id: int):
    db_doc = db.query(Document).filter(Document.id == doc_id).first()
    if db_doc:
        db.delete(db_doc)
        db.commit()
    return db_doc

# --- Analytics Operations ---
def log_event(db: Session, event_type: str, session_id: str = None, response_time_ms: float = None):
    event = AnalyticsEvent(
        event_type=event_type,
        session_id=session_id,
        response_time_ms=response_time_ms
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event
