import re
import os
from youtube_transcript_api import YouTubeTranscriptApi

class YouTubeService:

    # def __init__(self):
    #     self.storage_dir = "storage/transcripts"
    #     os.makedirs(self.storage_dir, exist_ok=True)

    def __init__(self):
    # Use absolute path
      script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
      self.storage_dir = os.path.join(script_dir, "storage", "transcripts")
      os.makedirs(self.storage_dir, exist_ok=True)
    
    def extract_video_id(self, url: str) -> str:
        patterns = [
            r'youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})',
            r'youtu\.be/([a-zA-Z0-9_-]{11})',
            r'youtube\.com/shorts/([a-zA-Z0-9_-]{11})',
        ]

        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
            
        raise ValueError("Invalid YouTube URL")
    
    async def fetch_and_save_transcript(self, url: str, language: str = "en") -> dict:
        video_id = self.extract_video_id(url)
        transcript_data = self._fetch_transcript_from_youtube(video_id, language)
        file_path = self._save_to_txt_file(video_id, transcript_data["text"])
        file_size = os.path.getsize(file_path)

        return {
            "video_id": video_id,
            "video_url": url,
            "file_path": file_path,
            "language": transcript_data["language"],
            "duration": transcript_data.get("duration"),
            "file_size": file_size
        }
    
    def _fetch_transcript_from_youtube(self, video_id: str, language: str) -> dict:
        try:
            api = YouTubeTranscriptApi()
            transcript_list = api.list(video_id)
            
            try:
                transcript_obj = transcript_list.find_transcript([language])
            except:
                transcript_obj = transcript_list.find_transcript(['en'])
            
            transcript = transcript_obj.fetch()
            full_text = self._merge_segments(transcript)
            
            duration = None
            if transcript:
                last = transcript[-1]
                if hasattr(last, 'start') and hasattr(last, 'duration'):
                    duration = int(last.start + last.duration)
                elif isinstance(last, dict):
                    duration = int(last.get('start', 0) + last.get('duration', 0))
            
            return {
                "text": full_text,
                "language": language,
                "duration": duration
            }
            
        except Exception as e:
            raise ValueError(f"Could not fetch transcript: {str(e)}")

    def _merge_segments(self, segments: list) -> str:
        texts = []
        for segment in segments:
            if hasattr(segment, 'text'):
                texts.append(segment.text.strip())
            elif isinstance(segment, dict):
                texts.append(segment.get("text", "").strip())
        
         
        full_text = "\n".join(texts)
        return full_text

    def _save_to_txt_file(self, video_id: str, text: str) -> str:
        
        try:
            existing_files = [f for f in os.listdir(self.storage_dir) if f.startswith("test") and f.endswith(".txt")]
            count = len(existing_files) + 1
        except:
            count = 1
        
       
        filename = f"test{count}.txt"
        file_path = os.path.join(self.storage_dir, filename)
        
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text)
        
        return file_path