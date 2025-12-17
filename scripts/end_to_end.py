import argparse
from pathlib import Path

from app.agent import run_once


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--no-tts", action="store_true")
    p.add_argument("--seconds", type=int, default=6)
    p.add_argument("--device", type=int, default=1)
    args = p.parse_args()

    res = run_once(seconds=args.seconds, device=args.device, speak=not args.no_tts)

    Path("data/transcript.txt").write_text(res.transcript, encoding="utf-8")
    Path("data/reply.txt").write_text(res.reply, encoding="utf-8")

    print("\n[transcript]\n" + (res.transcript or "[empty]"))
    print("\n[reply]\n" + res.reply)
    print(f"\n[saved] {res.input_wav}  {res.output_wav}  data/transcript.txt  data/reply.txt")


if __name__ == "__main__":
    main()
