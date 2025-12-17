import pyttsx3
from pathlib import Path

def speak_to_file(text: str, out_path: str) -> str:
    text = (text or "").strip()
    if not text:
        raise ValueError("text is required")

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    engine = pyttsx3.init()
    engine.save_to_file(text, str(out))
    engine.runAndWait()
    return str(out)
