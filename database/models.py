

from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime
from database.db import Base

class Transcript(Base):

    __tablename__ = "transcripts"

    video_id = Column(String, primary_key=True)

    video_url = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    language = Column(String, nullable=False)

    duration = Column(Integer, nullable=True)  
    file_size = Column(Integer, nullable=True)  
    status = Column(String, default="completed") 
    
    
    created_at = Column(DateTime, default=datetime.utcnow)