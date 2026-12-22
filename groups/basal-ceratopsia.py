"""Psittacosaurus sitting back: parrot beak, cheek horns, a brush of quills on the tail."""
from _dinosaur import *

BODY = [(22, 262, 4), (70, 262, 10), (120, 246, 22), (166, 212, 42), (208, 168, 40), (240, 130, 24), (262, 104, 19)]
HEAD = "M-22 -20 C-8 -42 26 -46 46 -32 C60 -26 72 -12 72 6 C73 18 68 26 62 30 C58 22 50 18 42 22 C26 32 0 34 -14 24 C-30 12 -32 -8 -22 -20Z"
quills = "".join(line(f"M{x} {y} q{-14 - i % 3 * 3} -34 {-26 - i % 2 * 8} {-52 - i % 3 * 7}", 2.6, ("#665d4b", "#857b67")[i % 2]) for i, (x, y) in enumerate((46 + i * 8, 254 - max(0, i - 4) * 3) for i in range(12)))
ART = f"""{ground()}
{leg("hf", (184, 236), (232, 238), (208, 270), (250, 288), 26, far=True)}{arm("af", (232, 158), (256, 184), (284, 180), 9, 4, rot=10, reach=8, nail=6, spread=16, far=True)}
{quills}{body("body", BODY, spots([(98, 240, 5), (124, 226, 6), (146, 200, 6), (150, 222, 5), (170, 172, 6), (176, 192, 5), (196, 142, 6), (200, 166, 6), (222, 122, 5), (224, 146, 5)]))}
{leg("h", (166, 236), (218, 240), (176, 272), (212, 289), 33)}
{at(270, 92, 4, shaded("head", HEAD, *STONE, '<path d="M50 -40 C54 -18 54 4 44 34 H84 V-34Z" fill="#5f5747"/>') + line("M58 16 C44 10 32 12 20 16") + eye(20, -14, 6.5) + '<ellipse cx="60" cy="-9" rx="2.600" ry="2" fill="#c2b9a4"/>' + at(0, 4, 0, shaded("cheek", "M10 -8 C2 4 -12 18 -30 26 C-26 8 -18 -6 -4 -14Z", *HORN)), 1.15)}
{arm("a", (218, 164), (232, 200), (264, 204), 11, 4, rot=22, reach=9, nail=7, spread=16)}"""
save(__file__, ART)
