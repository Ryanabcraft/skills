from math import cos, sin

from PIL import Image, ImageDraw


def paint(size, cue, local, frame, level):
    im = Image.new("RGB", (960, 540), "#ffe6bf")
    d = ImageDraw.Draw(im)
    ink = "#302640"

    def box(x, y, w, h, c, r=12):
        d.rounded_rectangle((x, y, x + w, y + h), r, c, ink, 4)

    def dot(x, y, r, c):
        d.ellipse((x - r, y - r, x + r, y + r), c, ink, 3)

    box(-30, 350, 1030, 220, "#d79770")
    for x in range(0, 960, 120):
        box(x, 205, 120, 160, "#88b6b1")
        box(x + 32, 222, 56, 10, "#fff5de")
    box(-10, 180, 980, 30, "#b17a5c")
    x = 367 + 6 * sin(frame * 0.5)
    box(x, 40, 224, 367, "#48c3c5", 22)
    box(x, 40, 224, 116, "#82e1d9", 22)
    box(x + 15, 184, 16, 80, "#fff4df")
    for k in range(3):
        y = 170 - (frame * 3 + k * 45) % 130
        a = x + 250 + 12 * sin(frame * 0.12 + k)
        dot(a, y, 7, "#a84065")
        d.line((a + 6, y, a + 6, y - 22, a + 20, y - 17), ink, 4)
    for idx, (cx, cy, skin, shirt) in enumerate(
        [(217, 239, "#ba6a44", "#f3b137"), (761, 155, "#ce8559", "#8766b9")]
    ):
        active = cue.get("who") == ("BIA", "PAI")[idx]
        direction = 1 - 2 * idx
        box(cx - 40, cy + 70, 80, 340 - cy, "#344465")
        box(cx - 60, cy + 56, 120, 300 - cy, shirt, 28)
        for side in [-1, 1]:
            a = cx + 55 * side
            b = cy + 96
            end = (
                a + side * 52,
                b + (30 if not active else -34 + 15 * cos(local * 0.2)),
            )
            d.line((a, b, *end), ink, 25)
            d.line((a, b, *end), skin, 18)
            dot(*end, 14, skin)
        cy += int(level * 7) if active else 0
        dot(cx, cy, 85, skin)
        if not idx:
            for k in range(6):
                dot(cx - 70 + k * 27, cy - 55 - 18 * sin(k * 0.6), 24, ink)
        else:
            for k in range(3):
                dot(cx - 16 + k * 14, cy - 83, 12, ink)
        for s in [-1, 1]:
            a = cx + 27 * s
            dot(a, cy, 22, "white")
            dot(a + direction * (10 if frame > 12 else 2), cy, 7, ink)
            d.line((a - 16, cy - 29 - level * 8 * active, a + 12, cy - 31), ink, 6)
        h = 3 + (level * 17 if active else 0)
        d.ellipse((cx - 14, cy + 40 - h, cx + 14, cy + 40 + h), ink)
    return im.resize(size)
