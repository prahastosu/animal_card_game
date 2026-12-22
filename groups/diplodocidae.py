"""Diplodocus cracking its whip tail: very long and level, low spines along the back, pencil-tooth snout."""
from _dinosaur import *

BODY = [(38, 34, 1), (16, 60, 1.6), (20, 100, 3), (54, 138, 7), (100, 152, 16), (150, 160, 34), (200, 168, 38), (246, 168, 26), (290, 152, 15), (334, 138, 11), (368, 136, 10)]
HEAD = "M-14 -10 C-2 -22 16 -20 30 -14 C46 -10 58 -6 64 0 C68 8 64 14 56 14 C38 14 18 17 4 16 C-12 14 -20 0 -14 -10Z"
spines = "".join(at(x, y, a, '<path d="M-4 -4 L11 1 L-4 5Z" fill="#5f5747"/>') for x, y, a in back(BODY, 26, -4, 2))
crack = line("M52 26 l10 -8 M54 36 l13 2 M44 22 l2 -12", 3, "#968d7b")
ART = f"""{ground()}
{column("hf", (170, 180), (184, 238), (176, 291), 22, far=True)}{column("ff", (244, 180), (256, 238), (252, 292), 17, far=True)}
{crack}{spines}{body("body", BODY)}
{column("h", (142, 176), (154, 236), (144, 293), 29)}{column("f", (218, 184), (228, 240), (222, 294), 21)}
{at(372, 132, 14, '<g fill="#f4efe3" stroke="#8c826c" stroke-width=".8">' + "".join(f'<path d="M{44 + i * 4} 11 v6 h3 v-6Z"/>' for i in range(5)) + "</g>" + shaded("head", HEAD, *STONE) + line("M62 11 C48 11 38 12 28 13") + eye(15, -4, 5) + '<ellipse cx="30" cy="-12" rx="3" ry="1.600" fill="#2f2a1e"/>', .96)}"""
save(__file__, ART)
