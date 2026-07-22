from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config.config import get_db_url
from database.schema import Base

# Import all models here so metadata is registered
from models.chat import Chat
from models.message import Message
from models.document import Document
from models.analytics import AnalyticsEvent

engine = create_engine(
    get_db_url(), 
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Initializes the database and creates tables if they don't exist."""
    Base.metadata.create_all(bind=engine)

def get_db():
    """Provides a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
