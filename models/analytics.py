from sqlalchemy import Column, Integer, String, Float
from database.schema import Base
from utils.time_utils import get_current_timestamp

class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, nullable=False)  # 'chat_started', 'document_uploaded', etc.
    session_id = Column(String, nullable=True)
    response_time_ms = Column(Float, nullable=True)
    created_at = Column(String, default=get_current_timestamp)
