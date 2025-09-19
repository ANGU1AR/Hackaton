from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from database import Base  # Убрал точку


class ProcessingTask(Base):
    __tablename__ = "processing_tasks"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    original_filename = Column(String)
    status = Column(String, default="pending")
    source_type = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    processed_at = Column(DateTime(timezone=True))