"""Choanoflagellates in a rosette: the closest living hint of how single cells first became animals."""
from _germ import *


def choano(a, d, s, c):
    w = germ(c)[2]
    col = "".join(line(f"M{k * 5.4:.1f} -26 L{k * 10:.1f} -70", 3, w) for k in range(-3, 4)) + line("M-30 -70 Q0 -78 30 -70 M-24 -50 Q0 -57 24 -50", 2, w)
    return at(224, 170, a, at(0, -d, 0, whip(0, -26, -90, 90, w, 7, 34) + f'<path d="M-17 -24 L-31 -70 Q0 -79 31 -70 L17 -24Z" fill="{mix(c, "#ffffff", .7)}" fill-opacity=".7"/>{col}' + skin("M0 -34 C20 -34 30 -16 28 4 C26 24 12 36 0 40 C-12 36 -26 24 -28 4 C-30 -16 -20 -34 0 -34Z", c, 5) + nucleus(0, -4, 10, "#7a4fa8"), s))


ART = f"""{deep("#1f4a74", "#bfe0f0")}<circle cx="224" cy="170" r="146" fill="#2f5f8f"/><circle cx="224" cy="170" r="34" fill="#f7d9a0"/>{"".join(choano(i * 45, 58, .84, ("#f0a85c", "#e87a8c")[i % 2]) for i in range(8))}{rod([(40, 60, 7), (58, 54, 7)], "#8fcf8a")}{rod([(400, 60, 7), (414, 74, 7)], "#8fcf8a")}{rod([(404, 270, 7), (420, 260, 7)], "#8fcf8a")}{rod([(36, 262, 7), (50, 274, 7)], "#8fcf8a")}"""
save(__file__, ART)
