

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from database import Base # Ensure your import path is correct

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    
    # server_default tells the database to handle the timestamp generation
    created = Column(DateTime(timezone=True), server_default=func.now()) 
    
    is_completed = Column(Boolean, default=False)
