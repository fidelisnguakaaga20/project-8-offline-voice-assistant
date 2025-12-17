from pathlib import Path
import uuid

from app.audio import record_wav
from app.stt import transcribe
from app.llm import generate_reply
from app.tools import (
    time_tool,
    calculator_tool,
    should_use_time_tool,
    should_use_calculator_tool,
)
from app.tts import speak_to_file

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def run_once(input_wav: str | None = None, seconds: int = 6, device: int | None = None) -> dict:
    """
    Stage-7:
    - If input_wav provided → use it
    - Else → record mic
    """

    # 1) INPUT AUDIO
    if input_wav:
        audio_path = Path(input_wav)
    else:
        audio_path = DATA_DIR / f"{uuid.uuid4()}.wav"
        record_wav(
            out_path=str(audio_path),
            seconds=int(seconds),
            sample_rate=16000,
            channels=1,
            device=device,
        )

    # 2) STT
    transcript = (transcribe(str(audio_path)) or "").strip()
    if not transcript:
        reply = "I didn't catch that. Please repeat."
        out_audio = DATA_DIR / f"{uuid.uuid4()}_tts.wav"
        speak_to_file(reply, str(out_audio))
        return {
            "transcript": "",
            "reply": reply,
            "output_audio": str(out_audio),
        }

    # 3) TOOL ROUTER (CALC FIRST — CRITICAL)
    if should_use_calculator_tool(transcript):
        reply = calculator_tool(transcript)
    elif should_use_time_tool(transcript):
        reply = time_tool(transcript)
    else:
        reply = generate_reply(transcript)

    # 4) TTS
    out_audio = DATA_DIR / f"{uuid.uuid4()}_tts.wav"
    speak_to_file(reply, str(out_audio))

    return {
        "transcript": transcript,
        "reply": reply,
        "output_audio": str(out_audio),
    }
