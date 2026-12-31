"""Optional online PT-BR casting for episode.py. Never overwrite recorded takes."""

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path


def preset(row, cast):
    role = row.get("who") or "NARRADOR"
    if role not in cast:
        raise ValueError(f"Missing role in cast.json: {role}")
    voice = cast[role]["voice"]
    if not voice.startswith("pt-BR-") or not voice.endswith("Neural"):
        raise ValueError(f"Expected a Brazilian neural voice for {role}")
    rate = row.get("rate", cast[role].get("rate", 0))
    pitch = row.get("pitch", cast[role].get("pitch", 0))
    if not all(type(x) is int and abs(x) <= 40 for x in (rate, pitch)):
        raise ValueError("Use integer rate (%) and pitch (Hz) within +/-40")
    words = row.get("spoken", row["text"]).strip()
    if not words or len(words) > 500:
        raise ValueError("Provide one short spoken phrase per take")
    return [
        f"--voice={voice}",
        f"--rate={rate:+d}%",
        f"--pitch={pitch:+d}Hz",
        f"--text={words}",
    ]


def synth(options, target):
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        raw = Path(tmp) / "raw.mp3"
        result = Path(tmp) / "take.wav"
        subprocess.run(
            ["edge-tts", *options, "--write-media", str(raw)], check=True, timeout=90
        )
        trim = "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-48dB:start_silence=0.08"
        subprocess.run(
            [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-i",
                str(raw),
                "-af",
                f"{trim},areverse,{trim},areverse",
                "-ac",
                "1",
                "-ar",
                "48000",
                str(result),
            ],
            check=True,
            timeout=30,
        )
        with wave.open(str(result), "rb") as w:
            if w.getnframes() < 2400:
                raise ValueError("Empty voice take")
        result.replace(target)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument(
        "--online",
        action="store_true",
        help="Send only missing spoken lines to Microsoft's online TTS via edge-tts",
    )
    args = parser.parse_args()
    root = args.project.resolve()
    source = (root / "lines.json").read_bytes()
    casting = (root / "cast.json").read_bytes()
    rows = json.loads(source.decode("utf-8-sig"))
    cast = json.loads(casting.decode("utf-8-sig"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty list")
    queue = {}
    for row in rows:
        if row.get("audio") or not row.get("text"):
            continue
        options = preset(row, cast)
        digest = hashlib.sha256(json.dumps(options).encode()).hexdigest()[:24]
        row["audio"] = f"takes/{digest}.wav"
        target = root / row["audio"]
        if not target.is_file():
            queue[target] = options
    if queue and not args.online:
        parser.error(
            f"{len(queue)} uncached takes. Use --online only for authorized text."
        )
    if queue and not all(shutil.which(tool) for tool in ("ffmpeg", "edge-tts")):
        parser.error("Install FFmpeg and edge-tts first")
    for i, (target, options) in enumerate(queue.items(), 1):
        target.parent.mkdir(exist_ok=True)
        print(f"Recording {i}/{len(queue)}", flush=True)
        synth(options, target)
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        out = Path(tmp) / "dubbed.json"
        out.write_text(
            json.dumps(
                {
                    "lines": rows,
                    "source": hashlib.sha256(source).hexdigest(),
                    "casting": hashlib.sha256(casting).hexdigest(),
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf8",
        )
        out.replace(root / out.name)
    print(f"Ready: {len(queue)} new takes, {len(rows)} cues")


if __name__ == "__main__":
    main()
