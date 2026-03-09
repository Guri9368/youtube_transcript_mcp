
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
import os

from models.schemas import (
    TranscriptRequest,
    TranscriptResponse,
    TranscriptListResponse,
    ErrorResponse
)

from services.youtube_service import YouTubeService
from database.db import get_db
from database.models import Transcript


router = APIRouter()
youtube_service = YouTubeService()

@router.post("/transcript", response_model=TranscriptResponse)
async def create_transcript(request: TranscriptRequest):

    try:
         video_id = youtube_service.extract_video_id(request.url)
         #check if alreaady exist
         db = next(get_db())
         existing = db.query(Transcript).filter(
         Transcript.video_id == video_id
         ).first()

         if existing:
              return TranscriptResponse(
                video_id=existing.video_id,
                video_url=existing.video_url,
                file_path=existing.file_path,
                language=existing.language,
                duration=existing.duration,
                file_size=existing.file_size,
                status=existing.status,
                created_at=existing.created_at,
                message="Already exists"

              )
         
         #fetch new transcript
         result = await youtube_service.fetch_and_save_transcript(
              url= request.url,
              language= request.language
         )

         #save to db
         transcript = Transcript(
            video_id=result["video_id"],
            video_url=result["video_url"],
            file_path=result["file_path"],
            language=result["language"],
            duration=result.get("duration"),
            file_size=result.get("file_size"),
            status="completed"
        )



         db.add(transcript)
         db.commit()
         db.refresh(transcript)

         return TranscriptResponse(
            video_id=transcript.video_id,
            video_url=transcript.video_url,
            file_path=transcript.file_path,
            language=transcript.language,
            duration=transcript.duration,
            file_size=transcript.file_size,
            status=transcript.status,
            created_at=transcript.created_at,
            message="Success"
         )
    
    except ValueError as e:
         
         raise HTTPException(status_code=400, detail={
              "error": "Bad Request",
              "message": str(e)
         })
    

    except Exception as e:
         raise HTTPException(status_code=500, detail= {
              "error": "server error",
              "message": str(e)
         })
    
@router.get("/transcripts", response_model=TranscriptListResponse)
async def list_transcripts():
     try: 
        db= next(get_db())
        transcripts= db.query(Transcript).order_by(
        Transcript.created_at.desc()
        ).all()

        return TranscriptListResponse(
              transcripts=[
                  TranscriptResponse(
                    video_id=t.video_id,
                    video_url=t.video_url,
                    file_path=t.file_path,
                    language=t.language,
                    duration=t.duration,
                    file_size=t.file_size,
                    status=t.status,
                    created_at=t.created_at
                )
                for t in transcripts
              ],
              total= len(transcripts)
               
          )
     
     except Exception as e:
         raise HTTPException(status_code=500, detail={
            "error": "Server Error",
            "message": str(e)
         })

@router.get("/download/{video_id}")
async def download_transcript(video_id: str):
    

    try:
        db = next(get_db())
        transcript = db.query(Transcript).filter(
            Transcript.video_id == video_id
        ).first()
        
        if not transcript:
            raise HTTPException(status_code=404, detail={
                "error": "Not Found",
                "message": "Transcript not found"
            })
        
        if not os.path.exists(transcript.file_path):
            raise HTTPException(status_code=404, detail={
                "error": "Not Found",
                "message": "File not found"
            })
        
        return FileResponse(
            path=transcript.file_path,
            media_type='text/plain',
            filename=f"{video_id}.txt"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail={
            "error": "Server Error",
            "message": str(e)
        })


@router.delete("/transcript/{video_id}")
async def delete_transcript(video_id: str):
    
    try:
        db = next(get_db())
        transcript = db.query(Transcript).filter(
            Transcript.video_id == video_id
        ).first()
        
        if not transcript:
            raise HTTPException(status_code=404, detail={
                "error": "Not Found",
                "message": "Transcript not found"
            })
        
        # Delete file
        if os.path.exists(transcript.file_path):
            os.remove(transcript.file_path)
        
        # Delete from database
        db.delete(transcript)
        db.commit()
        
        return {
            "success": True,
            "message": "Deleted",
            "video_id": video_id
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail={
            "error": "Server Error",
            "message": str(e)
        })
    




