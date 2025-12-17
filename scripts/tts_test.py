import sys
from pathlib import Path
from app.tts import tts_speak, tts_to_wav


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else "Hello world"
    print("[tts] text:", text)

    tts_speak(text)
    print("[tts] spoke")

    out_path = tts_to_wav(text, out_path="data/output.wav")
    p = Path(out_path)
    print("[tts] saved:", out_path, "exists:", p.exists(), "bytes:", (p.stat().st_size if p.exists() else 0))
