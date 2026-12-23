"""Nothosaurus: half seal, half crocodile; webbed feet, long neck, needle teeth like a fish trap."""
from _reptile import *

BODY = [(8, 236, 3), (54, 246, 9), (102, 240, 16), (150, 226, 27), (204, 212, 30), (250, 192, 23), (288, 162, 16), (314, 134, 13), (330, 122, 12)]
SKULL = "M-16 -10 C-2 -20 18 -19 34 -14 C54 -11 74 -7 80 0 C82 5 78 7 70 7 C46 7 20 9 -2 11 C-16 8 -22 -2 -16 -10Z"
JAW = "M-14 4 C10 6 44 4 74 5 C78 10 72 13 62 13 C38 15 10 16 -8 13Z"


def paddle(name, joints, w, rot, tones):
    x, y = joints[-1]
    return at(x, y, rot, f'<path d="M-6 -7 C10 -14 26 -18 36 -16 C34 -10 42 -6 44 0 C38 4 40 10 34 15 C20 15 6 11 -6 7Z" fill="{tones[2]}"/>' + line("M2 -3 L32 -13 M4 0 L40 0 M2 3 L31 12", 3, tones[1])) + shaded(name, tube(*[(*p, w * (1 - .3 * i)) for i, p in enumerate(joints)]), *tones)


ART = f"""{sea(30)}{bubbles(424, 78)}{fish("fish", 414, 190, 26, .72)}{fish("fish2", 376, 236, 20, .6)}
{paddle("ff", [(242, 212), (270, 232), (276, 258)], 13, 50, STONE_FAR)}{paddle("hf", [(158, 238), (178, 262), (160, 282)], 14, 110, STONE_FAR)}
{trunk("body", BODY, marks=stripe(BODY, .6, 10, MARK))}
{paddle("f", [(222, 218), (238, 250), (218, 274)], 17, 104, STONE)}{paddle("h", [(134, 238), (146, 268), (112, 282)], 18, 150, STONE)}
{at(334, 114, 14, teeth(76, 6, 24, 8, 9, 8) + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("head", SKULL, *STONE) + teeth(74, 5, 52, 6, 4, 11) + eye(20, -7, 4.6) + '<ellipse cx="52" cy="-7" rx="3" ry="1.600" fill="#2f2a1e"/>', 1.1)}"""
save(__file__, ART)
