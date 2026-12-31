"""Original synth score and Foley for this example only."""

import json
import wave
from pathlib import Path

import numpy as np

root = Path(__file__).parent
cues = {
    c["shot"]: c
    for c in json.loads((root / "timeline.json").read_text(encoding="utf8"))
}
with wave.open(str(root / "voice.wav")) as src:
    rate = src.getframerate()
    voice = (
        np.frombuffer(src.readframes(src.getnframes()), dtype="<i2").astype(float)
        / 32768
    )
music = np.zeros_like(voice)


def beat(shot):
    return cues[shot]["start"] / cues[shot]["fps"]


def sound(start, duration, hz, volume, kind="bell", end=None):
    a = round(rate * start)
    t = np.arange(min(round(duration * rate), len(voice) - a)) / rate
    phase = 2 * np.pi * np.cumsum(hz + ((end or hz) - hz) * t / duration) / rate
    env = np.minimum(1, t / 0.012) * np.clip((duration - t) / 0.054, 0, 1)
    if kind == "la":
        p = phase - 0.32 * np.cos(2 * np.pi * 5.7 * t) + 1.6 * np.exp(-t * 35)
        y = sum(
            np.sin(p * k)
            * (
                0.12 / k
                + np.exp(-(((k * hz - 800) / 170) ** 2)) * 0.49
                + np.exp(-(((k * hz - 1230) / 220) ** 2)) * 0.25
                + np.exp(-(((k * hz - 2600) / 310) ** 2)) * 0.08
            )
            for k in range(1, 13)
        )
        env *= np.minimum(1, t / 0.04)
    elif kind == "pop":
        y = np.sin(phase) * np.exp(-t * 14)
    elif kind == "pluck":
        y = (
            np.sin(phase) + 0.35 * np.sin(2 * phase) + 0.18 * np.sin(phase * 3)
        ) * np.exp(-t * 7)
    else:
        y = (
            np.sin(phase) + 0.5 * np.sin(phase * 2.01) + 0.18 * np.sin(phase * 4.1)
        ) * np.exp(-t * 4)
    music[a : a + len(t)] += volume * y * env


for i, hz in enumerate([392, 494, 587]):
    sound(0.05 + i * 0.22, 0.28, hz, 0.13, "la")
    sound(0.05 + i * 0.22, 0.38, hz / 2, 0.05, "pluck")
for i in range(round(beat("porta") * 2)):
    sound(0.8 + i * 0.5, 0.32, [131, 196, 165, 147][i % 4], 0.045, "pluck")
sound(beat("pai"), 0.17, 340, 0.085, "pop", 125)
sound(beat("fio") + 0.34 * (beat("porta") - beat("fio")), 0.46, 970, 0.076)
door = beat("porta")
sound(door + 0.13, 0.15, 190, 0.19, "pop", 47)
for i in range(6):
    sound(door + 0.33 + i * 0.095, 0.55, 440 * 2 ** (i / 5), 0.055)
solo = beat("palco")
for i, hz in enumerate([330, 392, 523, 494, 440, 392, 440]):
    sound(solo + 0.25 * i, 0.25, hz, 0.22, "la")
sound(solo + 1.75, 0.75, 523, 0.22, "la")
for i in range(10):
    sound(
        solo + 0.25 * i,
        0.3,
        [131, 196, 165, 196, 110, 165, 98, 147, 131, 196][i],
        0.12,
        "pluck",
    )
    if i % 2:
        for hz in (523, 659, 784):
            sound(solo + 0.25 * i, 0.18, hz, 0.04, "pluck")
sound(beat("olhar") + 0.42, 0.32, 476, 0.13, "pop", 98)
sound(beat("olhar") + 0.61, 0.5, 198, 0.1, "pluck")
mix = voice * (0.76 / max(0.01, np.max(abs(voice)))) + music
mix *= 0.87 / max(0.85, np.max(abs(mix)))
with wave.open(str(root / "mix.wav"), "wb") as out:
    out.setparams((1, 2, rate, 0, "NONE", "NONE"))
    out.writeframes((mix * 32767).astype("<i2").tobytes())
