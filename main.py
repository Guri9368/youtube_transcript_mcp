from fastapi import FastAPI
from api.routes import router
from database.db import init_db
import os

app = FastAPI(
            title= "Youtube Transcript API",
            description="Simple API to fetch YouTube video transcripts and save as .txt files",
            version="1.0.0")

app.include_router(router)



@app.on_event("startup")

async def startup():
    init_db()

    os.makedirs("storage/transcripts", exist_ok=True)

    print("app started!")
    print("Database initialized")
    print("Storage folder created")

@app.get("/")
async def root():

    return {
        "message": "Youtube Trnascript API",
        "status": "running",
        "endpoints": {
            "POST /transcript" : "Fetch transcript",
            "GET /transcripts": "List all transcripts",
            "GET /download/{video_id}": "Download .txt file",
            "DELETE /transcript/{video_id}": "Delete transcript"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)