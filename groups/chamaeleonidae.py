"""Panther chameleon: turret eye, casque, body flat like a leaf, gripping mitten feet, tail in a spiral."""
from math import cos, sin

from _reptile import *

SKIN = ("#5cc9b0", "#2fa08c", "#1d6f66")
FAR = ("#1d6f66", "#19615a", "#124844")
BODY = [(112, 196, 15), (146, 176, 29), (194, 158, 41), (242, 152, 36), (276, 146, 24)]
curl = [(56 + (37 - 31 * t) * cos(-.87 - 11.5 * t), 252 + (37 - 31 * t) * sin(-.87 - 11.5 * t), 8 - 5 * t) for t in [i / 24 for i in range(25)]]
TAIL = [(124, 192, 16), (100, 204, 11)] + curl
HEAD = "M-28 -8 C-30 -40 -16 -62 6 -66 C10 -48 26 -34 46 -24 C64 -16 76 -6 78 2 C80 10 72 14 62 14 C42 16 18 24 -4 22 C-22 18 -28 6 -28 -8Z"


def mitten(x, y, far=False):
    a, b = (FAR[1], FAR[2]) if far else (SKIN[1], SKIN[2])
    return at(x, y, 0, f'<path d="M-2 -8 C-14 -6 -18 8 -14 18 C-8 18 -4 10 0 2Z" fill="{b}"/><path d="M-2 -8 C12 -6 18 8 14 18 C8 18 4 10 -2 2Z" fill="{a}"/>')


ART = f"""{branch()}{leaf(396, 212, -44, 1)}{leaf(420, 206, 46, .9)}
{shaded("lf", tube((250, 180, 11), (282, 204, 7), (290, 230, 6)), *FAR)}{mitten(290, 232, True)}{shaded("hf", tube((152, 192, 12), (190, 214, 8), (184, 240, 6)), *FAR)}{mitten(184, 242, True)}
{shaded("tail", tube(*TAIL), *SKIN, rings(TAIL, 14, 5, "#d8503c", 8))}
{crest(BODY, 9, 3.5, "#e9d65c", 2, -4, 2)}
{trunk("body", BODY, SKIN, "#c7ead0", bands([(140, 146, 60, 8), (170, 128, 78, 9), (202, 114, 84, 9), (234, 112, 80, 9), (264, 118, 56, 8)], "#d8503c", .9) + stripe(BODY, .2, 7, "#eafaf0"))}
{shaded("h", tube((138, 190, 14), (112, 222, 9), (138, 244, 7)), *SKIN)}{mitten(138, 246)}{shaded("a", tube((238, 180, 13), (226, 212, 8), (240, 234, 7)), *SKIN)}{mitten(241, 236)}
{at(294, 134, 0, shaded("head", HEAD, *SKIN, '<path d="M-30 -2 C-24 -20 0 -14 10 6 L-10 24 H-34Z" fill="#e9d65c"/>' + line("M-14 -38 C4 -30 20 -22 34 -18", 4, "#d8503c")) + line("M74 6 C50 8 26 12 6 12", 2.6, "#124844") + '<circle cx="24" cy="-10" r="17" fill="#1d6f66"/><circle cx="23" cy="-11" r="15" fill="#e8772e"/><path d="M23 -26 V-20 M8 -11 H14 M38 -11 H33 M12 -22 L17 -17 M12 0 L17 -5 M34 -22 L30 -18 M34 0 L30 -5" stroke="#b34f1c" stroke-width="2"/><circle cx="26" cy="-11" r="5.500" fill="#17130d"/><circle cx="28" cy="-13" r="1.600" fill="#fff"/>', 1.1)}"""
save(__file__, ART)
