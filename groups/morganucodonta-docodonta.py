"""Castorocauda: a furry swimmer with a flat beaver tail and webbed feet, chasing a fish."""
from _reptile import *

BODY = [(96, 214, 14), (134, 206, 27), (188, 196, 33), (240, 184, 29), (278, 168, 22), (298, 160, 20)]
TAIL = "M112 202 C92 196 70 190 46 192 C22 194 12 206 14 220 C18 238 42 246 66 242 C88 238 104 232 116 226Z"
HEAD = "M-22 -18 C-10 -34 16 -34 34 -22 C52 -14 72 -6 78 4 C80 13 72 17 60 17 C38 18 16 22 -4 21 C-24 17 -30 -2 -22 -18Z"


def web(x, y, rot, tones):
    return at(x, y, rot, f'<path d="M-4 -6 L24 -17 L28 -6 L34 2 L28 9 L24 17 L-4 7Z" fill="{tones[2]}"/>' + line("M0 -2 L24 -14 M2 0 L32 2 M0 3 L24 14", 3, tones[1]))


ART = f"""{sea(30)}{bubbles(400, 92)}{fish("fish", 388, 236, 8, .8)}
{web(252, 252, 60, STONE_FAR)}{shaded("af", tube((250, 200, 14), (268, 226, 9), (254, 250, 7)), *STONE_FAR)}{web(140, 262, 120, STONE_FAR)}{shaded("hf", tube((152, 218, 16), (170, 242, 10), (142, 260, 7)), *STONE_FAR)}
{shaded("tail", TAIL, "#a39982", "#8c826c", "#665d4b", line("M36 194 L60 242 M58 190 L82 240 M20 206 L42 244 M80 192 L100 236 M30 238 L62 190 M52 244 L84 194 M74 242 L104 200 M14 222 L42 192", 2, "#766d59"))}
{fuzz(BODY, 6)}{trunk("body", BODY)}
{web(222, 254, 78, STONE)}{shaded("a", tube((224, 202, 17), (246, 228, 11), (222, 252, 8)), *STONE)}{web(98, 262, 140, STONE)}{shaded("h", tube((126, 218, 20), (144, 244, 12), (102, 258, 8)), *STONE)}
{at(306, 150, 14, shaded("head", HEAD, *STONE) + '<path d="M-12 -8 C-8 -15 2 -14 2 -6 C0 0 -10 0 -12 -8Z" fill="#5f5747"/>' + line("M75 9 C56 11 38 12 22 13", 2.2) + eye(27, -9, 5) + '<path d="M68 -5 C78 -6 82 1 76 6 C70 5 66 0 68 -5Z" fill="#2f2a1e"/>' + line("M56 6 L82 16 M54 9 L78 26 M57 3 L88 6", 1.6), 1.06)}"""
save(__file__, ART)
