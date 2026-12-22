"""Komodo dragon walking: heavy grey-brown body, folded neck, bowed legs, long forked tongue tasting the air."""
from _reptile import *

SKIN = ("#a89a82", "#857760", "#5c5142")
FAR = ("#5c5142", "#504638", "#3d352b")
BODY = [(6, 270, 3), (48, 256, 9), (96, 232, 17), (150, 206, 34), (208, 194, 40), (258, 182, 31), (292, 164, 23), (316, 152, 20)]
HEAD = "M-20 -18 C-4 -32 22 -30 42 -22 C62 -18 80 -10 84 0 C86 10 78 14 68 14 C46 16 22 22 0 22 C-20 18 -28 -4 -20 -18Z"
scales = "".join(dots(BODY, 3, 1.700, "#b9ac94", o, 26 + i, 66) for i, o in enumerate((.55, .3, .05, -.2)))
ART = f"""{ground(**SAND)}
{limb("af", [(268, 206), (304, 224), (302, 284)], 18, FAR, 5, 16, 14, 18, INK, 9)}{limb("hf", [(156, 220), (200, 240), (190, 286)], 20, FAR, 5, 16, 14, 18, INK, 9)}
{trunk("body", BODY, SKIN, "#b8aa8e", scales + line("M282 152 q-10 18 -2 38 M296 146 q-10 18 0 36", 3, "#5c5142"))}
{limb("h", [(136, 220), (178, 248), (148, 290)], 24, SKIN, 5, 14, 16, 18, INK, 10)}{limb("a", [(242, 206), (278, 238), (254, 290)], 21, SKIN, 5, 14, 16, 18, INK, 10)}
{at(322, 146, 10, '<path d="M72 8 C84 10 90 16 96 24 M90 16 C98 16 104 20 110 22" fill="none" stroke="#e8b84a" stroke-width="3.500" stroke-linecap="round"/>' + shaded("head", HEAD, *SKIN) + line("M80 8 C56 9 34 12 14 14", 2.6, "#3d352b") + look(26, -11, 5.4, "#c98a3a", "#2f2820", False, "#5c5142") + '<ellipse cx="72" cy="-5" rx="3" ry="2" fill="#2f2820"/>', 1.04)}"""
save(__file__, ART)
