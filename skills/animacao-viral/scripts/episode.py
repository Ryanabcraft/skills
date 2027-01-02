"""Build speech-locked cues, then render project-specific Pillow animation."""

import argparse
import array
import hashlib
import json
import math
import re
import runpy
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

RATE = 48000
FPS = 60
STEP = RATE // FPS
FF = ["ffmpeg", "-v", "error", "-nostdin", "-xerror"]


def stamp(frame):
    seconds, ms = divmod(round(frame * 1000 / FPS), 1000)
    minutes, s = divmod(seconds, 60)
    h, m = divmod(minutes, 60)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def speech(path):
    if not path.is_file():
        raise FileNotFoundError(path)
    pcm = subprocess.check_output(
        FF
        + [
            "-i",
            str(path.resolve()),
            "-vn",
            "-ac",
            "1",
            "-ar",
            str(RATE),
            "-f",
            "s16le",
            "-",
        ]
    )
    samples = array.array("h", pcm)
    if sys.byteorder != "little":
        samples.byteswap()
    peaks = [max(map(abs, samples[i : i + STEP])) for i in range(0, len(samples), STEP)]
    peak = max(peaks, default=0)
    if peak < 100:
        raise ValueError(f"Empty or near silent speech: {path}")
    return pcm, [
        round(math.sqrt(p / peak), 3) if p > peak * 0.045 else 0 for p in peaks
    ]


def build(root, dubbed=False):
    source = (root / "lines.json").read_bytes()
    if dubbed:
        doc = json.loads((root / "dubbed.json").read_text(encoding="utf8"))
        if (
            doc["source"] != hashlib.sha256(source).hexdigest()
            or doc["casting"]
            != hashlib.sha256((root / "cast.json").read_bytes()).hexdigest()
        ):
            raise ValueError("Changed script or cast. Run voices.py again.")
        rows = doc["lines"]
    else:
        rows = json.loads(source.decode("utf-8-sig"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a non-empty list of cues")
    cues, subs = [], []
    cursor = 0
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        tmp = Path(tmp)
        with wave.open(str(tmp / "voice.wav"), "wb") as track:
            track.setparams((1, 2, RATE, 0, "NONE", "NONE"))
            for i, row in enumerate(rows, 1):
                shot = row["shot"].strip()
                pause = row.get("pause", 0)
                if (
                    not shot
                    or not isinstance(pause, (int, float))
                    or not 0 <= pause <= 600
                ):
                    raise ValueError(f"Invalid shot or pause at cue {i}")
                # Captions and SRT are clean words only: direction tags from
                # the voice script never reach the screen.
                text = re.sub(
                    r"\s+", " ", re.sub(r"\[[^\]]+\]\s*", "", row.get("text", ""))
                ).strip()
                if bool(text) != bool(row.get("audio")) or (
                    not text and row.get("who")
                ):
                    raise ValueError(f"Pair speech with its transcript at cue {i}")
                pcm, mouth = speech(root / row["audio"]) if text else (b"", [])
                end = cursor + len(mouth)
                stop = end + round(pause * FPS)
                if stop == cursor:
                    raise ValueError(f"Zero length cue {i}")
                if text:
                    label = row.get("who", "").strip()
                    body = f"{label}: {text}" if label else text
                    subs.append(
                        f"{len(subs) + 1}\n{stamp(cursor)} --> {stamp(end)}\n{body}\n\n"
                    )
                track.writeframesraw(pcm)
                track.writeframesraw(bytes((stop - cursor) * STEP * 2 - len(pcm)))
                cues.append(
                    dict(
                        row,
                        fps=FPS,
                        text=text,
                        start=cursor,
                        end=end,
                        stop=stop,
                        mouth=mouth,
                    )
                )
                cursor = stop
        (tmp / "dialogue.srt").write_text("".join(subs), encoding="utf-8")
        (tmp / "timeline.json").write_text(
            json.dumps(cues, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        for name in ("voice.wav", "dialogue.srt", "timeline.json"):
            (tmp / name).replace(root / name)
    if __name__ == "__main__":
        from rhythm import review, summary

        print(summary(review(cues)))
    print(f"{len(rows)} cues, {cursor} frames, {cursor / FPS:.3f}s")


def caption(cue, width, font_path):
    from PIL import Image, ImageDraw, ImageFont

    size = round(width * 0.028)
    font = ImageFont.truetype(str(font_path), size)
    tag = ImageFont.truetype(str(font_path), round(size * 0.72))
    label = cue.get("who", "").strip().upper()
    pad = size // 2
    left = round(tag.getlength(label)) + 2 * pad if label else 0
    lines = []
    for raw in cue["text"].splitlines():
        line = ""
        for word in raw.split():
            proposal = (line + " " + word).strip()
            if font.getlength(proposal) > width * 0.88 - left - 2 * pad and line:
                lines.append(line)
                line = word
            else:
                line = proposal
        lines.append(line)
    w = math.ceil(max(map(font.getlength, lines))) + left + 2 * pad
    if len(lines) > 2 or w > width * 0.89:
        raise ValueError("Split caption at a breath: " + cue["text"])
    h = round(size * 1.35)
    panel = Image.new("RGBA", (w, h * len(lines) + pad))
    d = ImageDraw.Draw(panel)
    d.rounded_rectangle((0, 0, w - 1, panel.height - 1), pad, (18, 14, 30, 198))
    if label:
        d.text(
            (left / 2, panel.height / 2),
            label,
            cue.get("color", "#96f0dc"),
            tag,
            anchor="mm",
        )
    for n, line in enumerate(lines):
        x = left + (w - left - font.getlength(line)) / 2
        for word in line.split():
            color = "#ffdc65" if word == cue.get("hit") else "white"
            d.text(
                (x, pad / 2 + h * (n + 0.5)),
                word,
                color,
                font,
                anchor="lm",
                stroke_width=max(1, size // 24),
                stroke_fill="#211932",
            )
            x += font.getlength(word + " ")
    return panel


def render(root, args):
    cues = json.loads((root / "timeline.json").read_text(encoding="utf-8"))
    if not cues or any(c.get("fps") != FPS for c in cues):
        raise ValueError(f"Rebuild timeline and mix for {FPS} fps before rendering")
    width = args.width
    height = width * 9 // 16
    paint = runpy.run_path(str(root / "art.py"))["paint"]
    frames = cues[-1]["stop"]
    audio = root / args.audio
    with wave.open(str(audio), "rb") as wav:
        if abs(wav.getnframes() / wav.getframerate() - frames / FPS) > 1 / FPS:
            raise ValueError("Mix must match timeline duration")
    # Check fit before a long encode without retaining every RGBA panel.
    for cue in cues:
        if cue["text"]:
            caption(cue, width, root / args.font)
    target = root / args.output
    if target.exists():
        raise FileExistsError(f"Choose a new output: {target}")
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        movie = Path(tmp) / "film.mp4"
        cmd = FF + [
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-s",
            f"{width}x{height}",
            "-r",
            str(FPS),
            "-i",
            "-",
            "-i",
            str(audio.resolve()),
            "-c:v",
            "libx264",
            "-crf",
            "17",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            str(movie),
        ]
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
            for cue in cues:
                panel = caption(cue, width, root / args.font) if cue["text"] else None
                for frame in range(cue["start"], cue["stop"]):
                    local = frame - cue["start"]
                    talking = frame < cue["end"]
                    level = cue["mouth"][local] if talking else 0
                    img = paint((width, height), cue, local, frame, level)
                    if img.mode != "RGB" or img.size != (width, height):
                        raise ValueError(
                            "paint must return an RGB image of requested size"
                        )
                    if talking:
                        img.paste(
                            panel,
                            (
                                (width - panel.width) // 2,
                                int(height * 0.95) - panel.height,
                            ),
                            panel,
                        )
                    proc.stdin.write(img.tobytes())
        if proc.returncode:
            raise subprocess.CalledProcessError(proc.returncode, cmd)
        subprocess.run(FF + ["-i", str(movie), "-f", "null", "-"], check=True)
        movie.replace(target)
    print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["build", "render"])
    parser.add_argument("project", type=Path)
    parser.add_argument(
        "--width", type=int, choices=[640, 960, 1280, 1920], default=1920
    )
    parser.add_argument("--dubbed", action="store_true")
    parser.add_argument("--audio", default="voice.wav")
    parser.add_argument("--font", default="bold.ttf")
    parser.add_argument("--output", default="film.mp4")
    args = parser.parse_args()
    project = args.project.resolve()
    if args.action == "build":
        build(project, args.dubbed)
    else:
        render(project, args)
