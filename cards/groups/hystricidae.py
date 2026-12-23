"""Crested porcupine: black and white quills fanned out over the back, white crest on the neck."""
from _mammal import *

DARKS = ("#6a5a52", "#43372f", "#271e19")
BODY = [(116, 226, 34), (152, 208, 46), (206, 204, 46), (254, 202, 36), (282, 196, 27)]


def quill(x, y, a, length, w=4):
    parts = "".join(f'<path d="M{length * t:.0f} {-w * (1 - t * .8):.1f} L{length * u:.0f} {-w * (1 - u * .8):.1f} V{w * (1 - u * .8):.1f} L{length * t:.0f} {w * (1 - t * .8):.1f}Z" fill="{c}"/>' for t, u, c in ((0, .2, "#f1e0c2"), (.2, .42, "#3a2e28"), (.42, .64, "#f1e0c2"), (.64, .84, "#3a2e28")))
    return at(round(x, 1), round(y, 1), round(a, 1), parts + f'<path d="M{length * .84:.0f} {-w * .33:.1f} L{length} 0 L{length * .84:.0f} {w * .33:.1f}Z" fill="#f1e0c2"/>')


row = back(BODY, 0, 34, 2)
quills = "".join(quill(x, y + 8, -152 + 70 * i / (len(row) - 1), 112 - 24 * (i / (len(row) - 1)) ** 2 - (i % 3) * 9, 5.5) for i, (x, y, a) in enumerate(row))
short = "".join(quill(x + 6, y + 34, -166 + 66 * i / (len(row) - 1), 70 - (i % 3) * 7, 5.5) for i, (x, y, a) in enumerate(row[:-3]))
crest_ = "".join(at(-26 + i * 3.200, -22 - i * 1.200, -160 + i * 7, f'<path d="M0 -3 Q24 -7 {58 - (i % 2) * 8} 4 Q24 3 0 3Z" fill="{("#fbf3e4", "#cbb9a4")[i % 2]}"/>') for i in range(11))
ART = f"""{ground(**SAVANNA)}
{paw("hf", [(160, 238), (184, 260), (178, 286)], 16, far(DARKS), claws="#c9b59a")}{paw("af", [(266, 220), (288, 248), (292, 285)], 15, far(DARKS), claws="#c9b59a")}
{quills}{trunk("body", BODY, DARKS, None)}{short}
{paw("h", [(136, 240), (164, 264), (146, 289)], 22, DARKS, claws="#c9b59a")}{paw("a", [(244, 222), (268, 254), (260, 289)], 20, DARKS, claws="#c9b59a")}
{at(306, 188, 8, crest_ + shaded("head", "M-30 -20 C-20 -38 8 -40 30 -30 C54 -22 74 -8 76 8 C76 22 62 28 46 26 C22 30 -6 30 -24 22 C-38 10 -38 -6 -30 -20Z", *DARKS, '<path d="M50 -30 C60 -14 60 8 50 32 H90 V-30Z" fill="#8a7565"/>') + ear("e", -10, -18, -10, 9, 14, DARKS, "#a98f7e") + look(24, -10, 5, "#17100c", "#8a7565") + nose(72, 0, 7, "#2a1c16") + line("M70 14 C60 18 50 18 40 16", 2.200, "#1f1713") + whiskers(56, 8, 34, "#e6d8c4"), 1.06)}"""
save(__file__, ART)
