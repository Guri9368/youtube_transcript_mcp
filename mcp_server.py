

import asyncio
import os
import sys


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


sys.path.insert(0, SCRIPT_DIR)

from mcp.server import Server
from mcp.types import Tool, TextContent


server = Server("youtube-transcript")




@server.list_tools()
async def list_tools() -> list[Tool]:
   
    return [
        Tool(
            name="get_youtube_transcript",
            description="Fetch transcript from a YouTube video URL and save as text file. Returns the transcript text and file path.",
            inputSchema={
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "YouTube video URL (e.g., https://www.youtube.com/watch?v=VIDEO_ID)"
                    },
                    "language": {
                        "type": "string",
                        "description": "Language code for transcript (default: en)",
                        "default": "en"
                    }
                },
                "required": ["url"]
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: any) -> list[TextContent]:
    
    if name == "get_youtube_transcript":
        url = arguments.get("url")
        language = arguments.get("language", "en")
        
        if not url:
            return [TextContent(
                type="text",
                text="Error: YouTube URL is required"
            )]
        
        try:
            
            from services.youtube_service import YouTubeService
            
            
            storage_dir = os.path.join(SCRIPT_DIR, "storage", "transcripts")
            os.makedirs(storage_dir, exist_ok=True)
            
            youtube_service = YouTubeService()
            
           
            video_id = youtube_service.extract_video_id(url)
            
           
            result = await youtube_service.fetch_and_save_transcript(url, language)
            
        
            with open(result["file_path"], "r", encoding="utf-8") as f:
                transcript_text = f.read()
            
            
            response = f""" Successfully fetched YouTube transcript!

 Video ID: {result['video_id']}
 Language: {result['language']}
 Duration: {result.get('duration', 'N/A')} seconds
 Saved to: {result['file_path']}
 File size: {result.get('file_size', 'N/A')} bytes

📝 TRANSCRIPT:
{transcript_text}
"""
            
            return [TextContent(
                type="text",
                text=response
            )]
            
        except ValueError as e:
            return [TextContent(
                type="text",
                text=f"❌ Error: {str(e)}"
            )]
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"❌ Unexpected error: {str(e)}"
            )]
    
    return [TextContent(
        type="text",
        text=f"Unknown tool: {name}"
    )]


async def main():
    
    from mcp.server.stdio import stdio_server
    
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())