"""Plateosaurus rearing up to strip leaves: long neck, small head, big thumb claw, pear-shaped body."""
from _dinosaur import *

BODY = [(6, 268, 4), (54, 262, 12), (106, 244, 24), (152, 212, 44), (186, 168, 44), (216, 128, 28), (242, 92, 16), (266, 60, 12), (288, 44, 11)]
HEAD = "M-14 -10 C-2 -22 20 -22 36 -14 C52 -9 66 -2 74 4 C78 10 74 14 66 14 C46 15 26 18 8 17 C-10 16 -20 2 -14 -10Z"
LEAF = '<path d="M0 0 C14 -14 34 -14 46 0 C34 14 14 14 0 0Z" fill="#b3aa99"/><path d="M0 0 H40" stroke="#857b67" stroke-width="2"/>'
ART = f"""{ground(tufts=((14, 26, -7), (390, 30, -8), (408, 44, 5), (426, 26, 8)))}
<path d="M448 74 C420 60 396 54 362 58" fill="none" stroke="#968d7b" stroke-width="7" stroke-linecap="round"/>{at(362, 58, 168, LEAF, .9)}{at(384, 56, 118, LEAF, .9)}{at(392, 56, -104, LEAF, .9)}{at(412, 60, 84, LEAF)}{at(424, 64, -70, LEAF, .8)}
{leg("hf", (178, 214), (214, 232), (192, 262), (220, 288), 29, far=True, s=1.25)}{arm("af", (222, 134), (254, 150), (288, 136), 11, 4, rot=-6, reach=8, nail=8, spread=16, far=True)}
{body("body", BODY, bands([(70, 246, 20, 8), (98, 232, 26, 9), (124, 208, 32, 10), (150, 174, 34, 10), (176, 134, 34, 10), (206, 104, 26, 9), (230, 80, 18, 7), (250, 58, 14, 6)]))}
{leg("h", (150, 214), (188, 240), (156, 266), (172, 289), 36, s=1.4)}
{at(292, 40, -4, shaded("head", HEAD, *STONE) + line("M72 9 C52 10 38 12 24 13") + eye(20, -6, 5) + '<ellipse cx="66" cy="1" rx="2.400" ry="1.600" fill="#2f2a1e"/>', .92)}
{arm("a", (206, 146), (232, 178), (268, 170), 14, 4, rot=14, reach=9, nail=8, spread=16)}{claw(268, 162, -34, 24, 5, INK)}"""
save(__file__, ART)
