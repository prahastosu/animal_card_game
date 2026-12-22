"""Sarcosuchus: a crocodile as long as a bus, with a swollen nose and a small dinosaur strolling on its back."""
from _reptile import *

BODY = [(0, 272, 10), (46, 262, 19), (100, 244, 33), (160, 230, 43), (220, 226, 42), (262, 220, 33), (284, 214, 28)]
SKULL = "M-22 -18 C-10 -34 14 -34 28 -24 C52 -14 82 -12 106 -14 C118 -26 140 -24 144 -8 C148 4 144 14 136 14 C126 14 120 8 108 8 C70 8 34 12 4 16 C-20 16 -32 -2 -22 -18Z"
JAW = "M-14 8 C20 8 86 8 136 12 C144 16 140 24 130 25 C88 28 26 30 -4 26 C-18 22 -22 12 -14 8Z"
TINY = ('<path d="' + tube((-40, -34, 1), (-20, -36, 3), (0, -38, 7), (16, -46, 5), (22, -58, 3.5)) + '" fill="#8c826c"/><path d="M18 -64 C24 -68 34 -64 40 -58 C34 -54 24 -54 18 -56Z" fill="#8c826c"/>'
        + line("M-2 -34 L4 -20 L-6 -10 L0 0 H8 M4 -34 L14 -20 L6 -10 L14 -2 H20 M12 -42 L20 -36", 3.4, "#8c826c") + '<circle cx="27" cy="-61" r="1.500" fill="#2f2a1e"/>')
ART = f"""{ground()}
{limb("hf", [(164, 250), (196, 264), (190, 288)], 18, STONE_FAR, 4, 14, 13, 16)}{limb("af", [(262, 238), (296, 254), (296, 286)], 17, STONE_FAR, 5, 14, 13, 16)}
{scutes(BODY, 2, 64, 3, 11, 8)}{trunk("body", BODY, marks="".join(dots(BODY, 4, 4.500, MARK, o, 8 + i * 2, 60, 1.6) for i, o in enumerate((.6, .2))))}
{limb("h", [(132, 254), (170, 270), (146, 293)], 23, STONE, 4, 14, 15, 16)}{limb("a", [(238, 246), (276, 266), (254, 293)], 21, STONE, 5, 14, 15, 16)}
{at(296, 204, 0, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("head", SKULL, *STONE) + fangs([(136, 13, 11), (126, 12, 11)] + [(x, 9, 9) for x in range(46, 112, 11)], w=3) + fangs([(x, 11, -7) for x in range(52, 120, 11)], w=2.6) + eye(18, -17, 5.4) + '<ellipse cx="130" cy="-15" rx="4.500" ry="2.200" fill="#2f2a1e"/>')}
{at(196, 187, 0, TINY, .8)}"""
save(__file__, ART)
