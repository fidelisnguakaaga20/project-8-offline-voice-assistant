# Project 8 — Offline Voice Assistant (LLM + Tools + FastAPI)

🎥 **Loom Demo (Primary):**  
https://www.loom.com/share/fbfd050cf2d446a5b98e689b05b31d52

🎥 **YouTube Demo (Unlisted Backup):**  
https://youtu.be/pk8g1JZcru4

💻 **Source Code:**  
https://github.com/fidelisnguakaaga20/project-8-offline-voice-assistant

---

## Overview

This project is a **fully local, offline Voice Assistant** built as part of my **Master LLM Engineering Roadmap**.

The system can:
- Accept voice input (WAV audio)
- Transcribe speech to text (offline STT)
- Route requests through tools (time, calculator)
- Fall back to a local LLM for general reasoning
- Convert responses back to speech (offline TTS)

No paid APIs. No cloud services. Everything runs locally.

---

## Architecture (High Level)

Audio (WAV)
↓
Speech-to-Text (Whisper – offline)
↓
Agent Router
├─ Time Tool
├─ Calculator Tool
└─ Local LLM (TinyLlama)
↓
Text-to-Speech (pyttsx3 – offline)
↓
Output Audio (WAV)

yaml
Copy code

The system is exposed through a **FastAPI backend**.

---

## Features

- Offline Speech-to-Text (faster-whisper)
- Offline Text-to-Speech (pyttsx3)
- Local LLM reasoning (TinyLlama)
- Tool routing (calculator, time)
- Agent-style orchestration
- FastAPI backend with clear endpoints
- Swagger UI for testing
- Designed for extension (more tools, UI, memory)

---

## API Endpoints

| Method | Endpoint | Description |
|------|---------|------------|
| POST | `/stt` | Audio → transcript |
| POST | `/tts` | Text → speech |
| POST | `/chat` | Text → reply (tools + LLM) |
| POST | `/voice` | Audio → transcript → reply → speech |

Swagger UI available at:
http://127.0.0.1:8000/docs

yaml
Copy code

---

## Local Setup

### 1. Clone Repo
```bash
git clone https://github.com/fidelisnguakaaga20/project-8-offline-voice-assistant
cd project-8-offline-voice-assistant
2. Create Virtual Environment
bash
Copy code
python -m venv .venv
source .venv/Scripts/activate  # Windows
3. Install Dependencies
bash
Copy code
pip install -r requirements.txt
4. Start Server
bash
Copy code
uvicorn app.api:app --host 127.0.0.1 --port 8000
Example Tests
Speech-to-Text
bash
Copy code
curl -X POST -F "file=@data/input.wav" http://127.0.0.1:8000/stt
Chat (Tool Routing)
bash
Copy code
curl -X POST -H "Content-Type: application/json" \
-d "{\"text\":\"calculate 45 times 12\"}" \
http://127.0.0.1:8000/chat
Full Voice Pipeline
bash
Copy code
curl -X POST -F "file=@data/input.wav" http://127.0.0.1:8000/voice
Tech Stack
Python

FastAPI

HuggingFace Transformers

TinyLlama (local LLM)

faster-whisper (offline STT)

pyttsx3 (offline TTS)

sounddevice / soundfile

Torch (CPU)

Roadmap Alignment
This project maps directly to:

Month 3

Project 8 — Voice Assistant

Stages 0 → 7 completed

Stage 8 (UI) optional

Stage 9 (presentation) completed via Loom + YouTube

Status
✅ Fully functional
✅ Offline
✅ Recruiter-ready
✅ Demo recorded
✅ Ready for portfolio review

Author
Nguakaaga Mvendaga
LLM Engineer (FastAPI · Agents · RAG · Local AI Systems)

GitHub: https://github.com/fidelisnguakaaga20

Emmail: fidelisnguakaaga20@gmail.com