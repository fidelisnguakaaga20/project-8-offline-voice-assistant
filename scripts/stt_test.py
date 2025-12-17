import sys
from pathlib import Path
from app.stt import transcribe_file

if __name__ == "__main__":
    wav_path = sys.argv[1] if len(sys.argv) > 1 else "data/input.wav"
    print(f"[stt] wav: {wav_path}")

    text = transcribe_file(wav_path, model_size="base")

    out_path = Path("data/transcript.txt")
    out_path.write_text(text, encoding="utf-8")

    print("[stt] transcript:\n")
    print(text if text else "[empty transcript]")
    print(f"\n[stt] saved: {out_path}")
