
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class TranscriptRequest(BaseModel):

    url: str
    language: str = "en"

class TranscriptResponse(BaseModel):
    video_id: str
    video_url: str
    file_path: str
    language: str
    duration: Optional[int] = None
    file_size: Optional[int] = None
    status: str
    created_at: datetime
    message: Optional[str]

    class Config:
        orm_mode = True


class TranscriptListResponse(BaseModel):

    transcripts: List[TranscriptResponse]
    total: int 


class ErrorResponse(BaseModel):

    error: str
    message: str
    video_id: Optional[str] = None
    