"""Heterodontosaurus: fox-sized, tusks, short beak, a mane of bristles down the back and tail."""
from _dinosaur import *

BODY = [(12, 116, 3), (58, 140, 6), (108, 158, 11), (156, 168, 23), (204, 172, 28), (246, 156, 21), (270, 128, 13), (286, 104, 12)]
HEAD = "M-18 -16 C-6 -36 24 -38 42 -26 C58 -20 74 -8 82 2 C86 8 82 13 76 13 C54 14 34 18 14 22 C-8 24 -24 6 -18 -16Z"
JAW = "M2 18 C26 20 50 15 72 13 C74 20 66 26 52 29 C32 34 14 34 2 28Z"
bristles = "".join(line(f"M{x} {y} q{-6 - i % 2 * 3} -10 {-22 - i % 3 * 4} {-13 - i % 2 * 5}", 2.6, ("#665d4b", "#857b67")[i % 2]) for i, (x, y, a) in enumerate(back(BODY, 3, 68, 2)))
ART = f"""{ground(tufts=((22, 54, -9), (38, 72, 5), (54, 44, 11), (394, 48, -9), (410, 76, 6), (426, 50, 10)))}
{leg("hf", (194, 180), (224, 212), (206, 250), (232, 288), 19, far=True)}{arm("af", (250, 172), (270, 196), (296, 198), 8, 3, rot=30, reach=9, nail=8, far=True)}
{bristles}{body("body", BODY)}
{leg("h", (168, 172), (194, 214), (162, 250), (174, 288), 24)}
{at(288, 96, 4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("head", HEAD, *STONE, '<path d="M66 -24 C70 -8 72 4 68 24 H96 V-20Z" fill="#5f5747"/><path d="M-20 -30 C0 -44 40 -40 52 -18 C34 -22 10 -22 -20 -8Z" fill="#776c57"/>') + line("M66 14 C46 16 34 18 22 20") + '<g stroke="#8c826c"><path d="M52 14 L60 14 L57 32Z M60 20 L66 19 L62 3Z" fill="#fbf8f0"/></g>' + eye(26, -10, 7) + '<ellipse cx="74" cy="0" rx="2.200" ry="1.500" fill="#c2b9a4"/>', 1.12)}
{arm("a", (238, 174), (246, 204), (274, 212), 10, 3, rot=34, reach=10, nail=9)}"""
save(__file__, ART)
