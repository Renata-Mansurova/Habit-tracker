from sqlalchemy import Column, String, Integer, Boolean, DateTime, func
from backend.database import Base

class Habits(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    notes = Column(String)
    priority = Column(String)
    frequency = Column(String)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
