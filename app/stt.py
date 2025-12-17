from faster_whisper import WhisperModel

_MODEL_NAME = "base"
_model = None

def _get_model():
    global _model
    if _model is None:
        _model = WhisperModel(_MODEL_NAME, device="cpu", compute_type="int8")
    return _model

def transcribe(audio_path: str) -> str:
    model = _get_model()
    segments, _info = model.transcribe(audio_path)
    text = " ".join(seg.text.strip() for seg in segments).strip()
    return text
