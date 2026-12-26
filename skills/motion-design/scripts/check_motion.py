"""Measure near-static intervals in an encoded film. Python 3 + FFmpeg."""
import argparse
import json
import operator
from pathlib import Path
import subprocess
import sys

RATE = 10
THRESHOLD = 0.35


def window(value):
    start, end = map(float, value.split(":"))
    if not 0 <= start < end < float("inf"):
        raise argparse.ArgumentTypeError("expected START:END in seconds")
    return start, end


def frames(stream):
    while magic := stream.readline():
        if magic != b"P5\n":
            raise ValueError("unexpected PGM header")
        width, height = map(int, stream.readline().split())
        if width != 320 or height <= 0 or stream.readline() != b"255\n":
            raise ValueError("expected 320px 8-bit gray")
        pixels = stream.read(width * height)
        if len(pixels) != width * height:
            raise ValueError("incomplete frame")
        yield pixels


def measure(path, holds):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(path.resolve()),
           "-map", "0:v:0", "-vf", f"fps={RATE},scale=320:-2,format=gray",
           "-c:v", "pgm", "-f", "image2pipe", "-"]
    total = raw = declared = run = longest = 0
    first = None
    previous = None
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for current in frames(proc.stdout):
            if previous is not None:
                if len(current) != len(previous):
                    raise ValueError("frame dimensions changed")
                mad = sum(map(abs, map(operator.sub, current, previous))) / len(current)
                still = mad < THRESHOLD
                allowed = still and any(a <= total/RATE and (total+1)/RATE <= b
                                        for a, b in holds)
                raw += still
                declared += allowed
                total += 1
                run = run + 1 if still and not allowed else 0
                if run > longest:
                    longest = run
                    first = (total - run) / RATE
            previous = current
    if proc.returncode or not total:
        raise ValueError("decode failed or fewer than two samples")
    dead = raw - declared
    return dict(file=str(path), fps=RATE, width=320, mad_lt=THRESHOLD,
                pairs=total, raw=raw, raw_pct=100*raw/total, holds=holds,
                declared_s=declared/RATE, declared_pct=100*declared/total,
                undeclared_pct=100*dead/total, longest_undeclared_s=longest/RATE,
                longest_start_s=first, fluid_check=dead*100 < 5*total and longest <= 7)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--hold", action="append", type=window, default=[])
    args = parser.parse_args()
    try:
        report = measure(args.video, args.hold)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["fluid_check"] else 1)
