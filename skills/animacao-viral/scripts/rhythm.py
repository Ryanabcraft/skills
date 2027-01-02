"""Review speech windows without modifying the edit. Python standard library only."""

import argparse
import json
import math
from pathlib import Path
from statistics import median


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError(f"Invalid time: {value!r}")
    return value


def review(rows, *, seconds=False, duration=None, threshold=2.0):
    """Accept episode.py frames or explicit seconds. Merge overlapping actors."""
    if not isinstance(rows, list) or not rows or number(threshold) == 0:
        raise ValueError("Use a non-empty cue list and a positive review threshold")
    spans = []
    stop = 0.0
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"Expected an object at cue {index}")
        if seconds and "fps" in row:
            raise ValueError("Remove --seconds for a frame timeline")
        fps = 1 if seconds else number(row.get("fps"))
        if not fps:
            raise ValueError("FPS must be positive")
        start = number(row["start"]) / fps
        end = number(row["end"]) / fps
        tail = number(row.get("stop", row["end"])) / fps
        if not start <= end <= tail:
            raise ValueError(f"Invalid interval at cue {index}")
        stop = max(stop, tail)
        if end > start and (seconds or row.get("text")):
            spans.append((start, end, index))
    if duration is not None:
        if number(duration) + 1e-8 < stop:
            raise ValueError("Duration ends before the timeline")
        stop = duration

    gaps = []
    cursor = covered = 0.0
    for start, end, index in sorted(spans):
        if start > cursor + 1e-8:
            gaps.append((cursor, start, index))
        covered += max(0, end - max(start, cursor))
        cursor = max(cursor, end)
    if stop > cursor + 1e-8:
        gaps.append((cursor, stop, None))

    flagged = []
    for start, end, index in gaps:
        if end - start + 1e-8 >= threshold:
            flagged.append(dict(start=round(start, 3), end=round(end, 3),
                                seconds=round(end - start, 3), before_cue=index))
    internal = [b - a for a, b, i in gaps if a > 0 and i is not None]
    return dict(duration=round(stop, 3), speech_windows=round(covered, 3),
                outside_speech=round(stop - covered, 3),
                median_positive_inner_gap=round(median(internal), 3) if internal else None,
                review=flagged)


def summary(result):
    return (f"Speech windows {result['speech_windows']}s / {result['duration']}s"
            f" | outside speech {result['outside_speech']}s"
            f" | holds to inspect: {len(result['review'])}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("--seconds", action="store_true")
    parser.add_argument("--duration", type=float, help="Total seconds including tail")
    parser.add_argument("--threshold", type=float, default=2.0)
    args = parser.parse_args()
    try:
        data = json.loads(args.timeline.read_text(encoding="utf-8-sig"))
        report = review(data, seconds=args.seconds, duration=args.duration,
                        threshold=args.threshold)
    except (ValueError, KeyError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
