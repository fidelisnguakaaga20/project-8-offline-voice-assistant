from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from pathlib import Path
import shutil
import uuid

from app.stt import transcribe
from app.tts import speak_to_file
from app.agent import run_once

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Project 8 — Voice Assistant")


@app.post("/stt")
async def stt_endpoint(file: UploadFile = File(...)):
    file_id = f"{uuid.uuid4()}.wav"
    audio_path = DATA_DIR / file_id

    with audio_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = transcribe(str(audio_path))
    return {"audio_path": str(audio_path), "transcript": text}


@app.post("/tts")
async def tts_endpoint(payload: dict):
    text = (payload.get("text") or "").strip()
    if not text:
        return JSONResponse(status_code=400, content={"error": "text is required"})

    out_path = DATA_DIR / f"{uuid.uuid4()}_tts.wav"
    speak_to_file(text, str(out_path))
    return {"text": text, "audio_path": str(out_path)}


@app.post("/chat")
async def chat_endpoint(payload: dict):
    text = (payload.get("text") or "").strip()
    if not text:
        return JSONResponse(status_code=400, content={"error": "text is required"})

    from app.tools import (
        should_use_time_tool,
        should_use_calculator_tool,
        time_tool,
        calculator_tool,
    )
    from app.llm import generate_reply

    # tool routing: calculator first, then time, else LLM
    if should_use_calculator_tool(text):
        reply = calculator_tool(text)
    elif should_use_time_tool(text):
        reply = time_tool(text)
    else:
        reply = generate_reply(text)

    return {"input": text, "reply": reply}


@app.post("/voice")
async def voice_endpoint(file: UploadFile = File(...)):
    file_id = f"{uuid.uuid4()}.wav"
    audio_path = DATA_DIR / file_id

    with audio_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = run_once(input_wav=str(audio_path))

    return {
        "input_audio": str(audio_path),
        "transcript": result["transcript"],
        "reply": result["reply"],
        "output_audio": result["output_audio"],
    }
