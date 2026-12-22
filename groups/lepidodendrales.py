"""Scale tree of the coal swamps: bark stamped with leaf scars like crocodile skin, crowns 40 metres up."""
from _plant import *


def tree(x, base, s):
    tufts = lambda a, b: "".join(line(f"M{a} {b} l{26 * cos(radians(r)):.0f} {26 * sin(radians(r)):.0f}", 5, "#8c826c") for r in range(-170, 0, 17))
    return at(x, base, 0, line("M0 0 V-170 M0 -168 L-34 -206 M0 -168 L34 -206", 15, "#a39982") + line("M-34 -206 L-52 -232 M-34 -206 L-18 -236 M34 -206 L52 -232 M34 -206 L18 -236", 10, "#a39982") + "".join(tufts(a, b) for a, b in ((-52, -232), (-18, -236), (18, -236), (52, -232))), s)


scars = "".join(at(x + (j % 2) * 19, y, 0, '<path d="M0 -19 C9 -10 15 -4 15 0 C15 6 9 12 0 19 C-9 12 -15 6 -15 0 C-15 -4 -9 -10 0 -19Z" fill="#c2b9a4"/><path d="M0 -7 L7 0 L0 6 L-7 0Z" fill="#6b6250"/>') for j, y in enumerate(range(-10, 350, 21)) for x in range(20, 190, 38))
ART = f"""{outdoors("#e6e2da", "#d0cabd", "#b7ad9b", "#a39982")}{tree(244, 294, .74)}{tree(400, 292, .7)}{tree(326, 300, 1.1)}<path d="M180 312 C260 300 360 304 448 312 V333 H180Z" fill="#d9d4ca"/>{line("M230 322 h50 M330 320 h70", 4, "#f3f1ec")}{shaded("bark", "M22 -10 H170 C164 120 168 230 196 343 H-6 C26 230 28 120 22 -10Z", *STONE, scars)}"""
save(__file__, ART)
