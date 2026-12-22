"""Scelidosaurus browsing on low ferns: small head, rows of low studs, no plates or club."""
from _dinosaur import *

BODY = [(4, 176, 3), (52, 178, 10), (104, 172, 22), (156, 166, 40), (212, 172, 48), (262, 184, 38), (298, 200, 22), (328, 216, 17)]
HEAD = "M-14 -14 C2 -24 22 -22 36 -14 C50 -8 60 0 64 8 C66 16 60 20 52 19 C36 20 18 22 2 20 C-16 16 -22 -4 -14 -14Z"
studs = "".join(at(x, y, a, '<path d="M-3 -6 L9 0 L-3 6Z" fill="#5f5747"/>') for x, y, a in back(BODY, 8, -5, 3))
rows = "".join(f'<path d="M{x - 5} {y + 3} l5 -8 l6 8Z" fill="#5f5747"/><path d="M{x} {y - 5} l6 8 h-4Z" fill="#c2b9a4"/>' for i in range(3) for x, y in
               [(70 + j * 19, 172 + i * 19 - round(8 * (1 - abs(j - 6) / 6)) + max(0, j - 8) * 6) for j in range(13 - i)] if i < 1 or 3 < x / 19 < 14)
fern = "".join(at(388, 300, a, "".join(f'<path d="M{8 + i * 9} 0 q6 -10 14 -{13 - i} q-2 9 -8 13Z M{8 + i * 9} 0 q6 10 14 {13 - i} q-2 -9 -8 -13Z" fill="#968d7b"/>' for i in range(7)) + line("M0 0 H72", 2.4, "#776d5b")) for a in (-150, -118, -88, -58, -30))
ART = f"""{ground(tufts=((22, 30, -7), (36, 42, 4), (50, 26, 9)))}
{column("hf", (186, 186), (198, 240), (192, 291), 26, far=True)}{column("ff", (278, 200), (290, 244), (286, 292), 19, far=True)}
{studs}{body("body", BODY, rows)}
{column("h", (156, 180), (170, 238), (156, 293), 34)}{column("f", (252, 200), (258, 246), (252, 294), 23)}
{at(334, 218, 14, shaded("head", HEAD, *STONE, '<path d="M46 -14 L74 0 V26 H50 C54 14 52 0 46 -14Z" fill="#5f5747"/>') + line("M58 15 C44 14 32 15 20 14") + eye(18, -7, 5) + '<ellipse cx="54" cy="3" rx="2.200" ry="1.500" fill="#2f2a1e"/>', 1.02)}{fern}"""
save(__file__, ART)
