"""Frilled lizard in full threat: neck frill open like an umbrella, mouth gaping, tail stretched out."""
from math import cos, pi, sin

from _reptile import *

SKIN = ("#c9a274", "#a97f50", "#7a5733")
FAR = ("#7a5733", "#6b4b2b", "#523820")
BODY = [(10, 262, 2), (52, 268, 5), (100, 258, 9), (146, 236, 20), (192, 208, 27), (236, 180, 22), (268, 158, 17)]
rim = [((118 if i % 2 else 106) * cos(i * pi / 16), (118 if i % 2 else 106) * sin(i * pi / 16)) for i in range(33)]
rim = " ".join(f"{'M' if i == 0 else 'Q' if i % 2 else ''}{x:.1f} {y:.1f}" for i, (x, y) in enumerate(rim)) + "Z"
folds = "".join(at(0, 0, a, '<path d="M30 0 H100" stroke="#a3482a" stroke-width="3"/>') for a in range(0, 360, 20))
patches = "".join(at(0, 0, a + 10, f'<ellipse cx="{r}" rx="11" ry="6" fill="#f3c65c"/>') for a in range(0, 360, 20) for r in (74,))
ART = f"""{ground(**SAND)}
{limb("af", [(246, 200), (276, 226), (270, 280)], 12, FAR, 5, 10, 13, 18)}{limb("hf", [(160, 236), (196, 254), (176, 284)], 14, FAR, 5, 10, 14, 18)}
{trunk("body", BODY, SKIN, "#ecd9b4", rings(BODY, 7, 3, "#7a5733", 14, 56, 1.1, 0))}
{limb("h", [(144, 236), (180, 262), (148, 288)], 17, SKIN, 5, 10, 16, 18)}{limb("a", [(226, 200), (250, 236), (236, 288)], 14, SKIN, 5, 10, 14, 18)}
{at(318, 136, 0, shaded("frill", rim, "#f0a052", "#dd7436", "#a8492a", folds + patches), 1.04)}
{at(318, 136, 0, '<path d="M-24 6 C-28 34 -16 56 4 58 C24 56 34 34 30 6Z" fill="#a97f50"/><path d="M-18 6 C-20 30 -10 48 4 49 C18 48 26 30 24 6Z" fill="#e58a90"/><path d="M-6 28 C-4 18 12 18 14 28 C14 42 -6 42 -6 28Z" fill="#c65a68"/>' + shaded("head", "M4 -46 C24 -46 38 -30 38 -12 C38 2 32 12 24 14 C14 8 -6 8 -16 14 C-26 12 -32 2 -32 -12 C-32 -30 -16 -46 4 -46Z", *SKIN, '<path d="M-4 -46 H12 L10 10 H-2Z" fill="#c9a274"/>') + teeth(-14, 12, 22, 12, 7, 5) + '<g id="e">' + look(25, -18, 6, "#e8c23c", "#4a321c") + '</g>' + look(-17, -18, 6, "#e8c23c", "#4a321c") + '<circle cx="-1" cy="2" r="1.800" fill="#4a321c"/><circle cx="9" cy="2" r="1.800" fill="#4a321c"/>' + line("M-28 -28 L-8 -22 M36 -28 L16 -22", 4, "#7a5733"), 1.02)}"""
save(__file__, ART)
