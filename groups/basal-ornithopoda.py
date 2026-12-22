"""Hypsilophodon leaping a log: light, big-eyed, very long shins, tail as a counterweight."""
from _dinosaur import *

BODY = [(10, 176, 2), (56, 164, 6), (110, 148, 11), (162, 128, 24), (208, 114, 26), (246, 96, 17), (268, 76, 11), (286, 62, 11)]
HEAD = "M-14 -12 C0 -28 26 -28 40 -18 C54 -12 66 -3 72 4 C75 10 71 14 64 14 C46 15 26 18 8 19 C-10 18 -20 2 -14 -12Z"
LOG = '<path d="M170 296 L366 288 L368 312 L172 318Z" fill="#8c826c"/><path d="M170 296 L366 288 L366 296 L170 304Z" fill="#b7ad97"/><ellipse cx="368" cy="300" rx="8" ry="12" fill="#d6cdb9"/><ellipse cx="368" cy="300" rx="4" ry="6.500" fill="none" stroke="#8c826c" stroke-width="1.800"/>' + line("M196 306 L250 303 M274 306 L330 303", 2, "#665d4b")
ART = f"""{ground()}{LOG}
{leg("hf", (184, 132), (150, 168), (100, 176), (62, 214), 16, far=True, rot=70)}{arm("af", (238, 112), (262, 132), (290, 126), 6, 4, rot=10, reach=7, nail=5, spread=16, far=True)}
{body("body", BODY, bands([(48, 160, 12, 4), (70, 152, 15, 5), (94, 144, 18, 5), (118, 134, 22, 6), (142, 120, 26, 6), (184, 98, 32, 7), (208, 92, 32, 7), (232, 84, 26, 7), (254, 72, 18, 5)]))}
{leg("h", (174, 128), (226, 158), (230, 202), (284, 222), 21, rot=-8)}
{at(290, 56, 6, shaded("head", HEAD, *STONE, '<path d="M56 -20 C60 -4 60 8 56 26 H90 V-20Z" fill="#5f5747"/>') + line("M60 10 C46 11 34 13 22 14") + eye(22, -7, 7.5, False) + '<ellipse cx="62" cy="2" rx="2" ry="1.400" fill="#c2b9a4"/>', .96)}
{arm("a", (226, 118), (240, 146), (268, 150), 8, 4, rot=22, reach=8, nail=6, spread=16)}"""
save(__file__, ART)
