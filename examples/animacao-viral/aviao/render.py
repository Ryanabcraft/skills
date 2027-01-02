"""Render edited frames, retaining the published soundtrack."""
import argparse
import subprocess
from pathlib import Path

import numpy as np
import filme


def render(seconds):
    name = Path.cwd().name
    source = Path(name + ".mp4")
    if not source.is_file():
        raise FileNotFoundError(source)
    output = name + "-edit.mp4"
    pixels = np.empty((1080, 1920, 4), dtype=np.uint8)
    surface = filme.sk.Surface(pixels, colorType=filme.sk.kBGRA_8888_ColorType)
    filme.c = surface.getCanvas()
    filme.c.scale(2, 2)
    command = [
        "ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", "1920x1080", "-r", "60", "-i", "pipe:0", "-i", str(source),
        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "fast",
        "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", str(seconds),
        "-movflags", "+faststart", output,
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        with process.stdin as stream:
            for i in range(60 * seconds):
                filme.frame(i / 60)
                stream.write(pixels)
    if process.returncode:
        raise subprocess.CalledProcessError(process.returncode, command)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, choices=range(1, 31), default=30)
    render(parser.parse_args().seconds)
