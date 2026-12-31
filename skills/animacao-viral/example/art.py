"""Original mini-episode. Draw at a 960 x 540 design resolution."""

from contextlib import contextmanager
from functools import lru_cache
from math import cos, pi, sin

import skia as sk
from PIL import Image

INK = "312139"
CREAM = "fff3d1"
SKIN = "d67b54"
HAIR = "392039"
WHITE = "fffdf0"


def color(c):
    return int(c, 16) if len(c) == 8 else 0xFF000000 + int(c, 16)


@lru_cache(maxsize=256)
def brush(c, w=0):
    p = sk.Paint(AntiAlias=True)
    if isinstance(c, tuple):
        a, b, y, z = c
        p.setShader(
            sk.GradientShader.MakeLinear([(0, y), (0, z)], [color(a), color(b)])
        )
    else:
        p.setColor(color(c))
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeJoin(sk.Paint.kRound_Join)
        p.setStrokeCap(sk.Paint.kRound_Cap)
    return p


class Stage:
    def __init__(self, size):
        self.surface = sk.Surface(*size)
        self.c = self.surface.getCanvas()
        self.c.scale(size[0] / 960, size[1] / 540)

    @contextmanager
    def at(self, x=0, y=0, s=1, angle=0, sy=None):
        self.c.save()
        self.c.translate(x, y)
        self.c.rotate(angle)
        self.c.scale(s, s if sy is None else sy)
        yield
        self.c.restore()

    def style(self, fn, c, w, edge):
        if c:
            fn(brush(c))
        if w:
            fn(brush(edge, w))

    def box(self, x, y, w, h, r, c, line=3, edge=INK):
        self.style(
            lambda p: self.c.drawRoundRect(sk.Rect.MakeXYWH(x, y, w, h), r, r, p),
            c,
            line,
            edge,
        )

    def oval(self, x, y, w, h, c, line=3, edge=INK):
        self.style(
            lambda p: self.c.drawOval(sk.Rect.MakeXYWH(x - w, y - h, 2 * w, 2 * h), p),
            c,
            line,
            edge,
        )

    def path(self, points, c=None, w=3, edge=INK):
        p = sk.Path()
        p.moveTo(*points[0])
        for point in points[1:]:
            {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(point)](*point)
        if c:
            p.close()
        self.style(lambda b: self.c.drawPath(p, b), c, w, edge)

    def line(self, *points, w=3, c=INK):
        self.path(points, None, w, c)

    def star(self, x, y, r, c=CREAM):
        self.path(
            [
                (x, y - r),
                (x + 0.22 * r, y - 0.22 * r),
                (x + r * 0.76, y),
                (x + 0.22 * r, y + 0.22 * r),
                (x, y + r),
                (x - 0.22 * r, y + 0.22 * r),
                (x - 0.76 * r, y),
                (x - 0.22 * r, y - 0.22 * r),
            ],
            c,
            0,
        )

    def room(self):
        b, o, l = self.box, self.oval, self.line
        b(-400, -450, 1800, 1200, 0, ("ffce8d", "ffead0", -30, 370), 0)
        for i in range(-4, 13):
            for j in range(4):
                b(i * 90, 95 + j * 48, 89, 47, 5, "50fff6be", 1, "eeb18c")
        b(-50, -120, 332, 238, 18, "bc5c52")
        for i in range(2):
            x = i * 145 - 26
            b(x, -120, 143, 229, 12, "ee9468")
            b(x + 12, -70, 118, 157, 9, "ffa778", 2, "c66b58")
            b(x + (122 if i == 0 else 14), 50, 9, 34, 4, "ffdb7d", 2)
        b(668, -66, 270, 290, 12, "fff6d4")
        b(680, -54, 246, 264, 6, ("69cde7", "fef8cb", 0, 200))
        for x in range(680, 900, 40):
            b(x, 103 + 22 * sin(x), 41, 84, 5, "70c4bf", 0)
        for x in (699, 762, 849, 889):
            o(x, 162, 33, 53, "529f89", 0)
        b(795, -60, 12, 266, 1, CREAM, 2)
        b(656, 195, 294, 19, 7, CREAM)
        for x in range(652, 960, 45):
            b(x, -52, 48, 93, 20, "ed7360" if x % 2 else "ffd882", 2)
        b(-110, 273, 1240, 170, 2, "ae5551")
        for x in range(-90, 1100, 145):
            b(x, 279, 142, 148, 8, "df825b")
            b(x + 10, 290, 122, 126, 5, "f49968", 2, "c76756")
            b(x + 46, 301, 48, 9, 5, "ffdc88", 2)
        b(-110, 257, 1240, 23, 6, "fff1bd")
        for i in range(3):
            with self.at(90 + 63 * i, 253, 1 - 0.12 * i):
                b(-28, -78, 56, 78, 12, "fce1af")
                b(-29, -83, 58, 13, 4, "a9524b")
                b(-21, -66, 6, 48, 3, WHITE, 0)
                self.star(2, -36, 13, "c26a53")
        for i in range(7):
            with self.at(853, 215, 1, -65 + 21 * i):
                o(0, -32, 13, 42, "4c9270" if i % 2 else "93bd68")
        self.path([(817, 204), (889, 204), (880, 255), (826, 255)], "f07853")
        b(811, 199, 84, 13, 5, "ffb25e")
        b(-100, 439, 1250, 360, 0, ("efa06d", "ffd694", 439, 570), 2)
        for x in range(-150, 1200, 106):
            l((x, 440), (480 + (x - 480) * 1.8, 660), c="d58562", w=2)
        for y in (480, 540, 620):
            l((-100, y), (1150, y), c="d58562", w=2)
        self.path([(665, 42), (915, 42), (490, 438), (165, 438)], "2affffdd", 0)

    def fridge(self, t, opening=0):
        o, b, l = self.oval, self.box, self.line
        o(480, 440, 165, 15, "48352243", 0)
        with self.at(480, 440, 1, 1.2 * sin(t * 21) * (t < 0.8)):
            b(-128, -418, 256, 418, 29, "297588", 5)
            b(-124, -418, 242, 402, 26, ("7debdb", "3aa4b3", -400, -12), 4)
            b(-119, -413, 231, 122, 23, "8aefdf", 3)
            l((-101, -389), (-96, -400, -86, -400), (75, -400), w=6, c="cdffea")
            b(-98, -326, 85, 13, 6, "fff0be")
            b(-106, -271, 206, 235, 14, "244069")
            for y in (-198, -126, -60):
                b(-99, y, 190, 10, 3, "bbfdf8")
            if opening > 0:
                b(-102, -269, 198, 229, 12, "ffe9a8", 0)
                self.pudding(t, 0.37, 0, -139)
            with self.at(-124, -281, max(0.025, 1 - opening), 0, 1):
                b(0, 0, 242, 265, 19, ("6ae5cc", "37aaba", 0, 260), 4)
                b(12, 14, 7, 219, 4, "99f0d9", 0)
                b(205, 25, 16, 113, 7, "ffdc9d")
                b(206, 26, 8, 108, 4, WHITE, 0)
                with self.at(90, 91, 1, -8):
                    b(-41, -57, 82, 109, 2, "fff9d6", 2)
                    o(0, -52, 9, 9, "e45954")
                    o(15, -27, 9, 9, "ffc733", 0)
                    self.path([(-22, 25), (-22, 1), (18, 1), (18, 25)], "f6a966", 2)
                    self.path([(-29, 2), (-4, -19), (23, 2)], "ee6556", 2)
                    l((-33, 29), (28, 29), c="86bb65", w=5)
                self.star(161, 38, 19, "ffdc59")
                o(40, 192, 12, 12, "ff606a")
            if t < 0.834:
                for i in range(3):
                    with self.at(
                        -56 + i * 56,
                        -262 - ((t * 87 + i * 49) % 105),
                        1,
                        12 * sin(i + t * 7),
                    ):
                        l((0, 0), (0, -35), (19, -27), w=8)
                        o(-8, 0, 12, 9, "ffc452", 4)

    def face(self, dad, t, level, look, blink, shock):
        o, b, l, p = self.oval, self.box, self.line, self.path
        skin = "b96648" if dad else "e99363"
        if not dad:
            for side in [-1, 1]:
                with self.at(side * 74, -68 + sin(7 * t) * 3, 1, side * 12):
                    o(0, 0, 44, 43, HAIR, 4)
                    o(-12, -22, 23, 12, "673355", 0)
                    b(-30, 24, 57, 14, 7, "ffad39")
            o(0, -10, 100, 94, HAIR, 4)
        for side in [-1, 1]:
            o(86 * side, 10, 16, 22, skin, 4)
            l((side * 85, 16), (side * 94, 0, side * 95, 12), c="913d44", w=3)
        p(
            [
                (-86, -14),
                (-85, -106, 79, -113, 87, -20),
                (106, 87, 29, 88, 0, 88),
                (-50, 89, -99, 64, -86, -14),
            ],
            ("ec976a" if not dad else "d58051", skin, -24, 60),
            4,
        )
        p(
            [(-85, 21), (-65, 86, 55, 96, 89, 14), (87, 116, -83, 107, -85, 21)],
            "33821940",
            0,
        )
        if dad:
            p(
                [
                    (-85, 0),
                    (-115, -43, -83, -85, -62, -83),
                    (-76, -99),
                    (-36, -95, -24, -91),
                    (-1, -119, 47, -113, 62, -90),
                    (106, -91, 108, -50, 83, -3),
                    (73, -27),
                    (67, -59),
                    (6, -33, -38, -55, -65, -48),
                    (-76, -10),
                ],
                HAIR,
                4,
            )
            l((-7, -82), (28, -96, 50, -77), c="703e54", w=8)
            p(
                [
                    (-73, 51),
                    (-51, 72, -27, 65),
                    (0, 58, 28, 66),
                    (54, 75, 75, 44),
                    (58, 111, -50, 110, -73, 51),
                ],
                HAIR,
                2,
            )
        else:
            p(
                [
                    (-88, -5),
                    (-113, -107, -2, -113, 43, -83),
                    (80, -69, 96, -43, 85, -14),
                    (70, -15, 46, -30, 37, -56),
                    (20, -17, -23, -15, -41, -23),
                    (-26, -33, -28, -38),
                    (-64, -11, -80, -19),
                ],
                HAIR,
                3,
            )
            l((-59, -55), (-42, -74, -11, -75), c="733953", w=9)
            self.star(-65, -51, 17, "ffda55")
        for side in [-1, 1]:
            x = side * 34
            y = 5 if not dad else 0
            o(x * 1.48, 31, 17, 7, "77dd4b50", 0)
            if not dad:
                for k in range(3):
                    o(side * (45 + k * 6), 30 + k % 2 * 4, 1.6, 1.6, "a14641", 0)
            if blink < 0.18:
                l((x - 19, y), (x, y + 10, x + 19, y), w=5)
            else:
                h = (24 + 6 * shock) * blink
                o(x, y, 22, h, WHITE, 3)
                with self.at(x + look * 9, y + 2, 1, 0, blink):
                    o(0, 0, 11 - 3 * shock, 15 - 3 * shock, "683439", 2)
                    o(0, -2, 8 - 3 * shock, 12 - 3 * shock, INK, 0)
                    o(-3, -7, 4, 4, WHITE, 0)
                    o(4, 4, 2, 2, WHITE, 0)
            a = -26 - 11 * shock - 6 * level + side * 4
            l((x - 17, a + 3), (x - 4, a - 7, x + 16, a), w=6)
        if dad:
            for x in [-36, 36]:
                b(x - 32, -27, 64, 54, 18, "17a2ffff", 4)
            l((-4, -5), (4, -5), w=4)
        l((-3, 18), (-9, 26, 3, 25), c="9e4542", w=2)
        if level > 0.07:
            with self.at(
                0, 48, self.lip_width, 0, (0.28 + level * 0.88) * self.lip_height
            ):
                o(0, 0, 18, 16, "652035", 3)
                o(1, 8, 11, 5, "f96b71", 0)
                b(-12, -12, 24, 6, 3, WHITE, 0)
        elif shock > 0.5:
            o(0, 48, 6, 8, "602437", 3)
        else:
            l((-14, 48), (-5, 44, 13, 48), w=4)

    def actor(self, x, y, dad, t, level, look, tilt, arm, shock, blink=1):
        o, b, l, p = self.oval, self.box, self.line, self.path
        shirt = "45748c" if dad else "f36c54"
        with self.at(x, y, 1.13 if dad else 0.94):
            o(0, 204, 93, 10, "44392140", 0)
            for q in [-1, 1]:
                b(q * 26 - 18, 142, 36, 61, 11, "33405a", 4)
                b(q * 32 - 27, 184, 54, 22, 10, CREAM, 4)
            b(-60, 62, 120, 100, 25, shirt, 4)
            b(-58, 140, 116, 17, 7, "44292140", 0)
            if dad:
                p(
                    [
                        (-41, 69),
                        (-37, 126),
                        (40, 126),
                        (41, 67),
                        (54, 71),
                        (53, 160),
                        (-54, 160),
                        (-53, 72),
                    ],
                    "ffc770",
                    3,
                )
            else:
                self.star(0, 118, 22, "ffda70")
            for q in [-1, 1]:
                ang = arm if q == look else 76
                with self.at(49 * q, 93, q, 0, 1), self.at(0, 0, 1, ang):
                    skin = "bf704b" if dad else "ec9564"
                    b(0, -13, 82, 26, 13, skin, 4)
                    b(-5, -20, 39, 40, 10, shirt, 4)
                    o(85, 0, 18, 17, skin, 4)
                    if ang < 10:
                        b(80, -12, 40, 13, 6, skin, 3)
                        l((91, 2), (100, 4), w=2)
            with self.at(0, 0, 1, tilt):
                self.face(dad, t, level, look, blink, shock)

    def pudding(self, t, scale=1, x=480, y=280):
        o, b, l, p = self.oval, self.box, self.line, self.path
        with self.at(x, y, scale):
            o(0, 91, 186, 33, "4f2852", 4)
            o(0, 82, 189, 30, "cfe7ff", 5)
            o(0, 80, 156, 18, "c47639", 3)
            beat = sin(t * 4 * pi)
            with (
                self.at(0, 69, 1 + 0.05 * beat, 0, 1 - 0.07 * beat),
                self.at(0, 0, 1, 5 * sin(t * 2 * pi)),
            ):
                l((-86, -77), (-157, -67, -188, -135), w=10)
                o(-188, -135, 14, 15, WHITE, 4)
                p(
                    [
                        (-125, -10),
                        (-82, -160),
                        (-62, -202, 67, -200, 88, -165),
                        (129, -12),
                        (132, 25, -133, 26, -125, -10),
                    ],
                    ("ffdb61", "ff9e33", -155, 0),
                    5,
                )
                p(
                    [
                        (-101, -111),
                        (-85, -168),
                        (-49, -197, 61, -196, 85, -164),
                        (101, -117),
                        (78, -128, 78, -78, 61, -99),
                        (49, -143, 5, -97, -31, -117),
                        (-63, -141, -50, -67, -75, -107),
                        (-80, -127, -101, -111),
                    ],
                    "be4b24",
                    4,
                )
                o(0, -161, 85, 21, "ea7624", 4)
                o(-32, -164, 31, 6, "ffcb75", 0)
                l((5, -191), (15, -236, 47, -225), w=6)
                o(0, -191, 25, 24, "ed3851", 4)
                o(-8, -202, 7, 5, WHITE, 0)
                for q in [-1, 1]:
                    a = 46 * q
                    l((a - 16, -68), (a, -89, a + 16, -68), w=7)
                    o(a, -49, 16, 6, "f97b40", 0)
                o(0, -48, 21, 16 + 8 * cos(8 * pi * t), "592339", 4)
                o(0, -42 + 6 * beat, 13, 6, "fa5b66", 0)
                l((113, -49), (141, -6, 83, -15), (59, -40), w=10)
                with self.at(55, -35, 1, -36 + beat * 5):
                    b(-5, -6, 10, 84, 5, "acbfd8")
                    o(0, -18, 18, 29, "f2fcff", 4)
                    o(0, -20, 10, 18, "a9c1de", 0)
                    o(0, 18, 15, 15, WHITE)

    def scene(self, cue, local, frame, level):
        shot = cue["shot"]
        fps = cue["fps"]
        # The poses were authored in 24 Hz units. Sample continuously between keys.
        f = local * 24 / fps
        # Art-directed shapes for the three Portuguese takes. Retime on recast.
        keys = {
            "bia": [
                (0, "closed"),
                (2, "a"),
                (5, "e"),
                (15, "a"),
                (18, "e"),
                (21, "a"),
                (24, "e"),
                (28, "a"),
                (34, "a"),
                (39, "a"),
                (44, "o"),
            ],
            "pai": [(0, "e"), (5, "o"), (9, "teeth"), (11, "o")],
            "fio": [(0, "closed"), (2, "a"), (5, "e"), (8, "o"), (10, "e")],
        }
        shape = "a"
        for start, pose in keys.get(shot, []):
            if f >= start:
                shape = pose
        self.lip_width, self.lip_height = {
            "closed": (1, 0),
            "o": (0.62, 1),
            "a": (1, 1),
            "e": (1.17, 0.58),
            "teeth": (1, 0.27),
        }[shape]
        if shape == "closed":
            level = 0
        t = frame / fps
        u = local / (cue["stop"] - cue["start"])

        def ease(x):
            x = max(0, min(1, x))
            return x * x * (3 - 2 * x)

        if shot == "palco":
            self.box(0, 0, 960, 540, 0, ("401d50", "be4164", 0, 520), 0)
            for i in range(18):
                with self.at(480, 280, 1, 20 * i + 20 * t):
                    self.path([(0, 0), (-50, -660), (50, -660)], "26ffbf55", 0)
            for i in range(30):
                self.star(
                    480 + 450 * sin(32 * i),
                    260 + 230 * cos(71 * i),
                    7 + 6 * sin(t * 8 + i),
                    "ffde7d",
                )
            self.path([(405, 0), (556, 0), (790, 420), (183, 420)], "40fffba8", 0)
            self.oval(480, 422, 300, 55, "ffcf84", 0)
            self.pudding(local / fps, 1.12 + 0.09 * u, 480, 318)
            return
        if shot == "fio" and u > 0.34:
            self.box(-1, -1, 963, 543, 0, ("ffa766", "ffde87", 0, 520), 0)
            for i in range(22):
                with self.at(480, 238, 1, i * 360 / 22):
                    self.path([(0, 0), (-44, -690), (44, -690)], "54fff5ba", 0)
            with self.at(480, 245, 1 + 0.18 * sin((u - 0.34) * pi / 0.66), -14):
                self.line((0, 70), (37, 269, 201, 212, 0, 421), w=28)
                for x in [-39, 39]:
                    self.box(x - 12, -166, 24, 113, 12, "b5c5d4", 5)
                self.box(-92, -78, 184, 158, 28, "3b4058", 6)
                for y in range(-39, 48, 27):
                    self.box(-60, y, 120, 9, 4, "71667b", 0)
                self.box(46, 22, 660, 103, 48, "b9644a", 6)
                for j in range(3):
                    self.box(
                        -96 + j * 6, 17 + j * 32, 111 - j * 14, 35, 17, "dc8452", 4
                    )
                self.box(14, -12, 93, 48, 23, "e79561", 5)
            for x, y in [(240, 164), (644, 123), (305, 297)]:
                self.star(x, y, 29 + sin(t * 13) * 8)
            return
        zoom, cx, cy = {
            "musica": (2.62 + 0.14 * u, 480, 140),
            "bia": (1.63 + 0.08 * u, 310, 232),
            "pai": (1.76, 732, 183),
            "fio": (1.76, 732, 183),
            "porta": (1 + 0.22 * u, 480, 253),
            "olhar": (1.02 + 0.14 * ease(f / 5), 480, 214),
        }[shot]
        with self.at(480, 270, zoom), self.at(-cx, -cy):
            self.c.drawImageRect(
                kitchen(),
                sk.Rect.MakeXYWH(-40, -75, 1040, 720),
                sk.SamplingOptions(sk.FilterMode.kLinear),
            )
            self.fridge(
                t, ease((f - 4) / 13) if shot == "porta" else int(shot == "olhar")
            )
            shocked = shot == "olhar"
            for dad in [] if shot == "musica" else [False, True]:
                active = shot == ("pai" if dad else "bia") or (dad and shot == "fio")
                turn = ease((f - 6) / 5) if shocked else 0
                blink = (
                    0.08
                    if (
                        7 <= f < 9
                        and shocked
                        or (active and 4 <= f < 6 and shot != "fio")
                    )
                    else 1
                )
                look = -1 if dad else 1
                arm = 72 - 103 * ease((f - 5) / 9) if active else 73
                if shot == "fio" and dad:
                    arm = -26
                tilt = look * ((-8 + 12 * ease(f / 9)) if active else 3 + turn * 7)
                self.actor(
                    740 if dad else 208,
                    (204 if dad else 245)
                    + 2 * sin(t * 4 + dad)
                    - (11 * sin(pi * min(1, f / 8)) if active else 0),
                    dad,
                    t,
                    level if active else 0,
                    look,
                    tilt,
                    arm,
                    1 if shocked or shot in ("pai", "musica") else 0,
                    blink,
                )
        if shot == "porta":
            self.box(
                -1, -1, 965, 550, 0, f"{int(ease((f - 13) / 10) * 255):02x}fff4c4", 0
            )


@lru_cache(maxsize=1)
def kitchen():
    stage = Stage((2496, 1728))
    stage.c.resetMatrix()
    stage.c.scale(2.4, 2.4)
    stage.c.translate(40, 75)
    stage.room()
    return stage.surface.makeImageSnapshot()


def paint(size, cue, local, frame, level):
    stage = Stage(size)
    stage.scene(cue, local, frame, level)
    pix = (
        stage.surface.makeImageSnapshot()
        .toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
        .tobytes()
    )
    return Image.frombytes("RGB", size, pix, "raw", "RGBX")
