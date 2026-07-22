from sqlalchemy import Column, Integer, String, DateTime
from database.schema import Base
from utils.time_utils import get_current_timestamp

class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, unique=True, index=True, nullable=False)
    title = Column(String, default="New Conversation")
    created_at = Column(String, default=get_current_timestamp)
    updated_at = Column(String, default=get_current_timestamp)
