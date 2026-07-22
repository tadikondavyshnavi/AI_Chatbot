from sqlalchemy import Column, Integer, String, Text, ForeignKey, Float
from database.schema import Base
from utils.time_utils import get_current_timestamp

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, ForeignKey("chats.session_id"), nullable=False)
    role = Column(String, nullable=False)  # 'user' or 'assistant'
    content = Column(Text, nullable=False)
    intent = Column(String, nullable=True)
    sentiment = Column(String, nullable=True)
    confidence_score = Column(Float, nullable=True)
    created_at = Column(String, default=get_current_timestamp)
