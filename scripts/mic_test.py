from app.audio import record_wav

if __name__ == "__main__":
    info = record_wav(out_path="data/input.wav", seconds=5, sample_rate=16000, channels=1)
    print("device ok")
    print(f"saved: {info['out_path']}")
    print(f"sample_rate: {info['sample_rate']}")
    print(f"duration_sec: {info['seconds']}")
