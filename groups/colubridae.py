"""Garter snake sliding through grass: slim, dark, three yellow stripes, red tongue."""
from _reptile import *

SKIN = ("#5c7a5a", "#3b5640", "#25382b")
BODY_ = [(16, 262, 3), (50, 286, 7), (92, 282, 11), (120, 248, 13), (152, 218, 14), (194, 228, 15), (218, 264, 15), (254, 284, 15), (294, 266, 14), (310, 228, 13), (300, 190, 12), (316, 158, 11), (346, 150, 10)]
HEAD = "M-14 -8 C-6 -20 30 -18 46 -8 C56 -2 58 6 52 11 C36 17 8 18 -12 13Z"
ART = f"""{ground(**{**GRASS, "tufts": ((16, 60, -9), (34, 84, 6), (392, 74, -9), (410, 104, 6), (428, 66, 11))})}
{shaded("body", tube(*BODY_), *SKIN, dots(BODY_, 3, 2.400, "#17241c", .32, 6, None, 1.3) + dots(BODY_, 3, 2.400, "#17241c", -.3, 7, None, 1.3) + stripe(BODY_, .02, 4.5, "#f0d44e") + stripe(BODY_, .8, 3.5, "#d9d07a") + stripe(BODY_, -.8, 4, "#d9d07a"))}
<g fill="#5a8a38">{"".join(f'<path d="M{x} 304 q-2 -{h // 2} {b} -{h} q5 {h // 2} 9 {h}Z"/>' for x, h, b in ((66, 34, -5), (80, 46, 4), (172, 40, -6), (186, 56, 4), (200, 34, 8), (328, 38, -5), (342, 52, 5)))}</g>
{at(348, 148, 4, forked(50, 5, -6, "#d23c3c") + shaded("head", HEAD, *SKIN, '<path d="M-14 5 C8 4 34 4 58 8 V22 H-14Z" fill="#e4dfa0"/>') + line("M53 9 C38 9 24 9 10 10", 2, "#17241c") + look(28, -4, 5.4, "#d9a03a", "#17241c") + '<ellipse cx="50" cy="1" rx="1.600" ry="1.200" fill="#17241c"/>', 1.12)}"""
save(__file__, ART)
