"""Yangchuanosaurus looking back over its shoulder: low ridge along the back, knobbly snout."""
from _card import STONE, STONE_FAR, ground, save, shaded, tube
from _theropod import arm, at, body, eye, leg, line, teeth

BODY = [(6, 176, 2), (58, 166, 10), (116, 156, 20), (170, 154, 30), (226, 158, 36), (280, 148, 31), (314, 118, 21), (322, 86, 17), (310, 62, 16)]
RIDGE = tube(*[(x, y - r * .72, r * .62 + 3) for x, y, r in BODY[1:7]])
HEAD = "M-16 -18 C0 -30 22 -30 40 -26 C46 -32 54 -30 58 -24 C64 -29 72 -26 76 -19 C82 -22 90 -18 94 -10 C102 -4 102 8 95 12 C70 13 44 14 24 18 C0 24 -18 10 -16 -18Z"
JAW = "M0 14 C28 20 62 16 92 13 C92 21 84 26 70 28 C44 32 14 34 2 26Z"
ART = f"""{ground()}
{leg("far", (214, 166), (242, 212), (216, 250), (240, 287), 25, far=True)}
{arm("arm2", (288, 172), (304, 196), (328, 196), 8, far=True)}
{shaded("ridge", RIDGE, "#a39982", "#776c57", "#5f5747", line("".join(f"M{x} 100 v60 " for x in range(70, 330, 16)), 2, "#5f5747"))}
{body("body", BODY)}
{leg("near", (180, 160), (202, 210), (170, 248), (186, 287), 30)}
{at(314, 60, -4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(94, 11, 38, 14, 9, 7) + shaded("head", HEAD, *STONE) + line("M94 11 C72 12 50 13 30 16") + line("M46 -20 L72 -14", 3, "#776c57") + line("M44 -8 C50 -4 54 0 56 6") + eye(28, -11) + '<ellipse cx="91" cy="-2" rx="2.600" ry="1.800" fill="#2f2a1e"/>', -.98, .98)}
{arm("arm", (276, 178), (284, 206), (310, 214), 10)}"""
save(__file__, ART)
