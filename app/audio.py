import os
from pathlib import Path

import numpy as np
import sounddevice as sd
import soundfile as sf


def record_wav(out_path: str = "data/input.wav", seconds: int = 5, sample_rate: int = 16000, channels: int = 1, device: int | None = None):
    Path(os.path.dirname(out_path) or ".").mkdir(parents=True, exist_ok=True)
    print(f"[mic] recording {seconds}s @ {sample_rate}Hz device={device}")
    audio = sd.rec(int(seconds * sample_rate), samplerate=sample_rate, channels=channels, dtype="float32", device=device)
    sd.wait()
    audio = np.squeeze(audio)
    sf.write(out_path, audio, sample_rate)
    return {"out_path": out_path, "seconds": seconds, "sample_rate": sample_rate}
