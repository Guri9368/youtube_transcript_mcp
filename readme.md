# 🎥 YouTube Transcript API with MCP Integration

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-green)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey)
![MCP](https://img.shields.io/badge/MCP-0.9.0-orange)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

**A production-ready REST API for fetching YouTube video transcripts with AI integration**

[Features](#-features) • [Installation](#-installation) • [API Usage](#-api-usage) • [MCP Integration](#-mcp-integration) • [Documentation](#-documentation)

</div>

---

## 🌟 Overview

A comprehensive FastAPI-based backend application that fetches YouTube video transcripts and saves them as text files. The project includes both a standalone REST API and an optional MCP (Model Context Protocol) server for seamless Claude AI integration.

### 📖 Project Story

This project was built in two phases:

**Phase 1: YouTube Transcript REST API** ✅
- Complete FastAPI backend
- YouTube transcript fetching (no API key required)
- SQLite database for metadata storage
- File-based transcript storage
- Full CRUD operations

**Phase 2: MCP Server Integration** ✅
- Custom MCP server for Claude Desktop
- Natural language interface
- AI-powered transcript analysis
- Seamless integration with existing API

---

## ✨ Features

### Core API Features

- 🎯 **Zero-Cost Transcript Fetching** - Uses free `youtube-transcript-api` library (no YouTube API key needed)
- 💾 **Dual Storage System** - SQLite for metadata + local files for transcript text
- 🌍 **Multi-Language Support** - Fetch transcripts in any available language
- 🔄 **Automatic Deduplication** - Prevents re-fetching existing transcripts
- ⚡ **High Performance** - Built with FastAPI and async operations
- 📊 **Rich Metadata** - Stores video duration, file size, timestamps
- 🔧 **RESTful Design** - Standard HTTP methods and status codes

### MCP Integration Features (Optional)

- 🤖 **AI-Powered Access** - Use Claude Desktop to fetch transcripts with natural language
- 🔗 **Seamless Integration** - MCP server connects your API to Claude AI
- 💬 **Conversational Interface** - No need for curl commands or API calls
- 🧠 **Smart Analysis** - Claude can automatically analyze and summarize video content

---

## 🏗️ Architecture

### System Overview
```
┌─────────────────────────────────────────────────────────┐
│                     YouTube Transcript App               │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐                  ┌─────────────────┐  │
│  │   FastAPI    │◄─────REST────────│   API Clients   │  │
│  │   Backend    │                  │  (curl, Postman)│  │
│  └──────┬───────┘                  └─────────────────┘  │
│         │                                               │
│         ├─────────►┌──────────────────┐                │
│         │          │ YouTube Service  │                │
│         │          │  (Fetch Logic)   │                │
│         │          └──────────────────┘                │
│         │                                               │
│         ├─────────►┌──────────────────┐                │
│         │          │  SQLite Database │                │
│         │          │   (Metadata)     │                │
│         │          └──────────────────┘                │
│         │                                               │
│         └─────────►┌──────────────────┐                │
│                    │  File Storage    │                │
│                    │  (.txt files)    │                │
│                    └──────────────────┘                │
│                                                          │
│  ┌──────────────┐                  ┌─────────────────┐  │
│  │  MCP Server  │◄─────stdio───────│ Claude Desktop  │  │
│  │  (Optional)  │                  │      (AI)       │  │
│  └──────┬───────┘                  └─────────────────┘  │
│         │                                               │
│         └─────────►(Uses FastAPI logic internally)      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Technology Stack

**Backend Framework:**
- FastAPI 0.110.0 - Modern, high-performance web framework
- Uvicorn - ASGI server for running FastAPI

**Database:**
- SQLite 3 - Lightweight, serverless database
- SQLAlchemy 2.0.25 - SQL toolkit and ORM

**Data Validation:**
- Pydantic 2.6.0 - Data validation using Python type hints

**Core Functionality:**
- youtube-transcript-api 0.6.2 - Free transcript fetching library

**AI Integration (Optional):**
- MCP SDK 0.9.0 - Model Context Protocol for Claude Desktop

---

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)
- Claude Desktop (optional, for MCP features)

### Step 1: Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/youtube-transcript-mcp.git
cd youtube-transcript-mcp
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Create Storage Directory
```bash
# Windows
mkdir storage\transcripts

# macOS/Linux
mkdir -p storage/transcripts
```

### Step 5: Verify Installation
```bash
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

---

## 💻 API Usage

### Starting the Server
```bash
python main.py
```

The API will be available at: `http://localhost:8000`

### API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 📚 API Endpoints

### 1. POST `/transcript` - Fetch New Transcript

Fetch a YouTube transcript and save it to database + file storage.

**Request:**
```bash
curl -X POST "http://localhost:8000/transcript" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "language": "en"
  }'
```

**Request Body:**
```json
{
  "url": "string (required)",
  "language": "string (optional, default: 'en')"
}
```

**Response (Success - 200):**
```json
{
  "video_id": "dQw4w9WgXcQ",
  "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "file_path": "storage/transcripts/test1.txt",
  "language": "en",
  "duration": 212,
  "file_size": 3456,
  "status": "completed",
  "created_at": "2026-03-09T18:30:00.123456",
  "message": "Success"
}
```

**Response (Already Exists):**
```json
{
  "video_id": "dQw4w9WgXcQ",
  "message": "Already exists",
  ...
}
```

**Error Response (400):**
```json
{
  "detail": {
    "error": "Bad Request",
    "message": "Invalid YouTube URL"
  }
}
```

---

### 2. GET `/transcripts` - List All Transcripts

Retrieve all saved transcripts with metadata.

**Request:**
```bash
curl http://localhost:8000/transcripts
```

**Response (200):**
```json
{
  "transcripts": [
    {
      "video_id": "dQw4w9WgXcQ",
      "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
      "file_path": "storage/transcripts/test1.txt",
      "language": "en",
      "duration": 212,
      "file_size": 3456,
      "status": "completed",
      "created_at": "2026-03-09T18:30:00"
    },
    ...
  ],
  "total": 5
}
```

---

### 3. GET `/download/{video_id}` - Download Transcript File

Download the transcript as a .txt file.

**Request:**
```bash
curl http://localhost:8000/download/dQw4w9WgXcQ -o transcript.txt
```

**Response:**
- Returns `.txt` file with transcript content
- Content-Type: `text/plain`
- Filename: `{video_id}.txt`

**Error (404):**
```json
{
  "detail": {
    "error": "Not Found",
    "message": "Transcript not found"
  }
}
```

---

### 4. DELETE `/transcript/{video_id}` - Delete Transcript

Remove transcript from both database and file storage.

**Request:**
```bash
curl -X DELETE http://localhost:8000/transcript/dQw4w9WgXcQ
```

**Response (200):**
```json
{
  "success": true,
  "message": "Deleted",
  "video_id": "dQw4w9WgXcQ"
}
```

---

## 🏗️ Project Structure
```
youtube-transcript-mcp/
│
├── api/
│   ├── __init__.py
│   └── routes.py                  # API endpoint definitions
│
├── database/
│   ├── __init__.py
│   ├── db.py                      # Database connection & session
│   └── models.py                  # SQLAlchemy ORM models
│
├── models/
│   ├── __init__.py
│   └── schemas.py                 # Pydantic request/response schemas
│
├── services/
│   ├── __init__.py
│   └── youtube_service.py         # Core YouTube transcript logic
│
├── storage/
│   └── transcripts/               # Saved transcript .txt files
│
├── main.py                        # FastAPI application entry point
├── mcp_server.py                  # MCP server for Claude integration
├── requirements.txt               # Python dependencies
├── transcripts.db                 # SQLite database (auto-created)
├── README.md                      # This file
└── .gitignore                     # Git ignore rules
```

---

## 🗄️ Database Schema

### Transcripts Table
```sql
CREATE TABLE transcripts (
    video_id TEXT PRIMARY KEY,        -- YouTube video ID
    video_url TEXT NOT NULL,          -- Full YouTube URL
    file_path TEXT NOT NULL,          -- Path to .txt file
    language TEXT NOT NULL,           -- Transcript language
    duration INTEGER,                 -- Video duration (seconds)
    file_size INTEGER,                -- File size (bytes)
    status TEXT DEFAULT 'completed',  -- Processing status
    created_at DATETIME               -- Timestamp
);
```

**Fields Explained:**
- `video_id`: Unique identifier from YouTube URL
- `video_url`: Original URL provided by user
- `file_path`: Relative path to saved transcript file
- `language`: Language code (e.g., "en", "es", "fr")
- `duration`: Total video length in seconds
- `file_size`: Size of saved .txt file in bytes
- `status`: Processing status (currently always "completed")
- `created_at`: Timestamp when transcript was fetched

---

## 🤖 MCP Integration (Optional)

### What is MCP?

Model Context Protocol (MCP) is a standard for connecting AI assistants like Claude to external tools and data sources. Our MCP server allows Claude Desktop to fetch YouTube transcripts using natural language.

### Prerequisites for MCP

- Claude Desktop application installed
- Your YouTube Transcript API working

### MCP Server Setup

#### Step 1: Locate Claude Config Folder

**Windows:**
```
%APPDATA%\Claude\
```

**macOS:**
```
~/Library/Application Support/Claude/
```

**Linux:**
```
~/.config/Claude/
```

#### Step 2: Create/Edit Configuration

Edit `claude_desktop_config.json` in the Claude folder:
```json
{
  "mcpServers": {
    "youtube-transcript": {
      "command": "C:/Users/YOUR_NAME/youtube-transcript-mcp/venv/Scripts/python.exe",
      "args": [
        "C:/Users/YOUR_NAME/youtube-transcript-mcp/mcp_server.py"
      ],
      "description": "Fetch YouTube video transcripts"
    }
  }
}
```

**Important Notes:**
- Use **absolute paths** (full path from C:/ or ~/)
- Use **forward slashes** `/` even on Windows
- Point to your **virtual environment Python** (not system Python)

**Find Your Paths:**
```bash
# Find Python path
where python          # Windows
which python          # macOS/Linux

# Get current directory
cd                    # Windows
pwd                   # macOS/Linux
```

#### Step 3: Restart Claude Desktop

1. Close Claude Desktop completely
2. Check Task Manager/Activity Monitor for any remaining processes
3. End all Claude processes
4. Reopen Claude Desktop

#### Step 4: Verify Integration

In Claude Desktop, type:
```
What tools do you have available?
```

You should see `youtube-transcript` or `get_youtube_transcript` listed!

### Using MCP with Claude

Once configured, you can use natural language:

**Example Commands:**
```
Get the transcript of this YouTube video: https://www.youtube.com/watch?v=VIDEO_ID

Fetch and summarize this video: https://youtu.be/VIDEO_ID

What does this video talk about? https://www.youtube.com/watch?v=VIDEO_ID
```

Claude will automatically:
1. Call your MCP server
2. Fetch the transcript using your API
3. Save it to your storage folder
4. Display the full transcript with metadata
5. Analyze and summarize if requested

---

## 🔧 Technical Implementation

### How It Works

**1. URL Processing:**
```python
# Extract video ID from various URL formats
https://www.youtube.com/watch?v=VIDEO_ID
https://youtu.be/VIDEO_ID
https://www.youtube.com/shorts/VIDEO_ID
```

**2. Transcript Fetching:**
- Uses `youtube-transcript-api` library
- No API key required (scrapes public captions)
- Supports multiple languages
- Free and unlimited usage

**3. Storage Strategy:**
- **Database:** Stores metadata (video_id, duration, file_size, etc.)
- **File System:** Stores actual transcript text as .txt files
- **Naming:** Sequential naming (test1.txt, test2.txt, etc.)

**4. Data Flow:**
```
User Request
    ↓
FastAPI Endpoint
    ↓
YouTube Service (extract ID)
    ↓
Check Database (duplicate?)
    ↓
Fetch from YouTube
    ↓
Save to File (.txt)
    ↓
Save to Database (metadata)
    ↓
Return Response
```

---

## 🐛 Troubleshooting

### Common Issues & Solutions

#### 1. "Could not fetch transcript"

**Possible Causes:**
- Video has no captions/subtitles
- Video is private or deleted
- Invalid YouTube URL
- Language not available

**Solution:**
- Verify video has captions on YouTube
- Try different language code
- Check URL format

#### 2. "Permission denied: storage"

**Cause:** Storage folder doesn't exist

**Solution:**
```bash
mkdir -p storage/transcripts
```

#### 3. Port 8000 already in use

**Cause:** Another application using port 8000

**Solution:**
```bash
# Change port in main.py
uvicorn.run(app, host="0.0.0.0", port=8001)
```

#### 4. MCP Server "Failed" Status

**Possible Causes:**
- Wrong Python path in config
- Relative paths instead of absolute
- Storage folder doesn't exist
- Import errors

**Solutions:**
1. Check paths are absolute
2. Verify Python is from venv
3. Create storage folder
4. Check Claude Desktop logs

**View MCP Logs:**
Claude Desktop → Settings → Developer → Local MCP servers → View Logs

---

## 📊 Performance & Limitations

### Performance

- **Transcript Fetch Time:** 1-3 seconds per video
- **Database Operations:** < 100ms
- **File I/O:** < 50ms
- **API Response Time:** ~2 seconds total

### Limitations

**YouTube Transcript API:**
- Only works with videos that have captions
- Cannot fetch auto-generated captions in some cases
- No rate limiting (free and unlimited)

**Storage:**
- SQLite handles millions of records efficiently
- File storage limited by disk space
- No built-in cleanup mechanism

**Language Support:**
- Depends on available YouTube captions
- Falls back to English if requested language unavailable

---

## 🚀 Future Enhancements

Potential features for future versions:

- [ ] Playlist support (fetch all videos in playlist)
- [ ] Export to multiple formats (PDF, DOCX, JSON)
- [ ] Full-text search across transcripts
- [ ] Video metadata extraction (title, channel, views)
- [ ] Automatic language detection
- [ ] Translation support
- [ ] Transcript timestamps preservation
- [ ] Web UI dashboard
- [ ] Docker containerization
- [ ] PostgreSQL support for production
- [ ] API authentication
- [ ] Rate limiting
- [ ] Webhook notifications

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs

1. Check existing issues
2. Create new issue with:
   - Clear description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details

### Suggesting Features

1. Open an issue with "Feature Request" label
2. Describe the feature
3. Explain use case
4. Discuss implementation

### Pull Requests

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Make your changes
4. Add tests if applicable
5. Commit (`git commit -m 'Add some AmazingFeature'`)
6. Push (`git push origin feature/AmazingFeature`)
7. Open Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**MIT License Summary:**
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ℹ️ License and copyright notice required

---

## 🙏 Acknowledgments

**Libraries & Tools:**
- [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) - Free transcript fetching
- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - SQL toolkit
- [Pydantic](https://docs.pydantic.dev/) - Data validation
- [Uvicorn](https://www.uvicorn.org/) - ASGI server

**Inspiration:**
- [Anthropic](https://www.anthropic.com/) - Claude AI and MCP protocol
- Open source community

---

## 📞 Support & Contact

**Issues:** [GitHub Issues](https://github.com/Guri9368/youtube-transcript-mcp/issues)

**Email:** gurigurmeet1234567@gmail.com


---

## 📈 Project Stats

- **Language:** Python 3.8+
- **Framework:** FastAPI
- **Database:** SQLite
- **Lines of Code:** ~500
- **API Endpoints:** 4
- **Dependencies:** 6 core packages
- **License:** MIT
- **Status:** Production Ready ✅

---

<div align="center">

### 🎬 Built with ❤️ for YouTube Content Analysis

**⭐ Star this repo if you find it useful!**

**🔗 Share with others who might benefit**

---

*From a standalone FastAPI backend to AI-integrated MCP server*

</div>