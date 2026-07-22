from sqlalchemy import Column, Integer, String
from database.schema import Base
from utils.time_utils import get_current_timestamp

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    file_type = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    chunk_count = Column(Integer, default=0)
    created_at = Column(String, default=get_current_timestamp)
