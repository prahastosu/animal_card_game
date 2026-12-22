"""Acrocanthosaurus: tall fleshy ridge from neck to tail, very large deep head."""
from math import pi, sin

from _card import STONE, ground, save, shaded, smooth
from _theropod import arm, at, body, eye, leg, line, teeth

BODY = [(6, 146, 3), (56, 152, 12), (112, 158, 22), (168, 160, 32), (224, 164, 38), (276, 154, 33), (306, 136, 25), (324, 124, 22)]
top = [(x + nx * r, y + ny * r) for x, y, r, nx, ny in smooth(BODY)][8:]
high = [(x, y - 40 * sin(pi * min(1, i / (len(top) - 6))) ** .6) for i, (x, y) in enumerate(top)]
RIDGE = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in high + [(x, y + 14) for x, y in top[::-1]]) + "Z"
rays = line("".join(f"M{x:.0f} {y + 8:.0f} L{x - 4:.0f} {y - 30:.0f} " for x, y in top[6:-12:3]), 3, "#5f5747")
HEAD = "M-18 -24 C2 -36 30 -36 54 -30 C78 -26 98 -16 106 -4 C110 6 106 13 98 14 C70 15 42 16 22 20 C-4 26 -22 8 -18 -24Z"
JAW = "M0 16 C28 22 66 18 98 15 C98 25 88 31 72 33 C46 37 14 38 0 28Z"
ART = f"""{ground()}
{leg("far", (212, 172), (244, 216), (222, 252), (250, 287), 28, far=True)}
{arm("arm2", (284, 180), (296, 206), (320, 208), 9, far=True)}
{shaded("ridge", RIDGE, "#a39982", "#776c57", "#665d4b", rays)}
{body("body", BODY)}
{leg("near", (178, 166), (202, 216), (164, 250), (180, 287), 34)}
{at(324, 114, 8, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(98, 13, 36, 16, 10, 9) + shaded("head", HEAD, *STONE) + line("M98 13 C76 14 52 15 32 18") + line("M50 -16 C60 -12 66 -4 66 4 M36 -2 C42 2 44 8 40 13") + line("M46 -26 C64 -24 82 -18 94 -10", 4, "#776c57") + eye(30, -14) + '<ellipse cx="98" cy="-3" rx="3" ry="2.200" fill="#2f2a1e"/>', 1.04)}
{arm("arm", (274, 186), (280, 214), (304, 224), 11)}"""
save(__file__, ART)
