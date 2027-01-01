"""Optional online PT-BR casting for episode.py. Never overwrite recorded takes."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path

TAG = re.compile(r"\[([^\]]+)\]\s*")

# edge-tts has no inline direction tags. Strip them from the spoken text and
# turn the first tag of a cue into rate/pitch deltas; split cues at emotional
# turns so each take carries one delivery. Unknown tags strip silently.
PROSODY = {
    "warm": (-5, -2), "affectionate": (-5, -2), "playful": (5, 5),
    "teasing": (5, 5), "deadpan": (-10, -5), "sarcastic": (-5, -3),
    "whispering": (-10, -5), "murmuring": (-10, -5), "nervous": (10, 8),
    "suddenly alarmed": (15, 12), "alarmed": (15, 12), "tense": (5, 5),
    "panicking": (20, 15), "shouts": (10, 15), "shouting": (10, 15),
    "terrified": (15, 18), "crying": (-10, 5), "sobbing": (-15, 5),
    "laughing": (5, 8), "giggling": (10, 10), "excited": (15, 10),
    "relieved": (-10, -3), "exhausted": (-15, -8), "furious": (10, 8),
    "pleading": (-5, 8), "suspicious": (-5, -3), "conspiratorial": (-10, -5),
    "lying": (10, 5), "proud": (-5, 3), "sheepish": (-10, 3),
}


def untag(words):
    """Return (clean spoken text, first direction tag or None)."""
    tags = TAG.findall(words)
    clean = re.sub(r"\s+", " ", TAG.sub("", words)).strip()
    return clean, (tags[0].strip().lower() if tags else None)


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
    words, tag = untag(row.get("spoken", row.get("directed", row["text"])).strip())
    if tag in PROSODY:
        d_rate, d_pitch = PROSODY[tag]
        rate = max(-40, min(40, rate + d_rate))
        pitch = max(-40, min(40, pitch + d_pitch))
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
