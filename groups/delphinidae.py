"""Bottlenose dolphin leaping clear of the sea."""
from _mammal import *

HIDE = fur("#6f8ba3")
BODY = [(82, 214, 9), (104, 172, 20), (150, 122, 36), (212, 96, 43), (274, 108, 39), (312, 134, 28)]
wave = lambda y, c, o=0: f'<path d="M-20 {y} ' + " ".join(f"q28 {-9 if (i + o) % 2 else 9} 56 0" for i in range(9)) + f' V340 H-20Z" fill="{c}"/>'
FL = "M-8 -12 C14 -16 42 -4 58 18 C48 24 28 20 14 16 C2 16 -10 12 -8 -12Z"
drops = "".join(f'<path d="M{x} {y} q-5 9 0 13 q5 -4 0 -13Z" fill="#8cc8d2"/>' for x, y in ((66, 250), (90, 236), (112, 226), (132, 238), (150, 214), (58, 272), (170, 236)))
ART = f"""{wave(258, "#a9d8dc")}{drops}<path d="M56 296 C62 270 74 268 80 282 C90 256 104 258 108 280 C120 264 132 272 136 296Z" fill="#e6f5f5"/>
{at(84, 212, -66, shaded("fl", "M8 -8 C-8 -14 -28 -32 -50 -34 C-50 -20 -42 -8 -30 2 C-40 12 -46 26 -44 38 C-26 30 -6 16 10 8Z", *HIDE))}
<path d="M176 70 C172 44 156 32 138 28 C146 42 144 62 150 84Z" fill="#55708a"/>{at(250, 142, 78, shaded("f2", FL, *far(HIDE)), .85)}
{at(324, 144, 42, shaded("beak", "M-12 -14 C8 -12 30 -8 46 -2 C54 4 52 14 42 16 C22 20 2 20 -14 16Z", *HIDE, '<path d="M-16 6 C8 8 30 6 54 4 V26 H-16Z" fill="#dfe6e8"/>'))}
{trunk("body", BODY, HIDE, "#e9eef0", stripe(BODY, .35, 12, "#5d7891"), low=1.0, deep=.62)}
{at(324, 144, 42, line("M50 5 C30 8 8 10 -8 2", 2.600, "#3f5468"))}{look(302, 124, 4.600, "#1c1614", "#4c6378")}
{at(256, 140, 60, shaded("f1", FL, *HIDE), 1.0)}
{wave(290, "#6fb0bf", 1)}{line("M180 310 h60 M300 304 h60 M50 316 h50", 3, "#a9d8dc")}"""
save(__file__, ART)
