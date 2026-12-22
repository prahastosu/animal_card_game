"""Pelagornis stretching the widest wings of any bird on a sea cliff: bony teeth along its beak."""
from _bird import FAR_FEATHERS
from _feather import *

BODY = [(128, 236, 12), (160, 220, 30), (204, 196, 34), (238, 168, 22), (256, 142, 16)]
ART = f"""{swell(272, "#dedad2")}{shaded("cliff", "M60 350 C66 300 90 278 140 272 C190 266 250 266 284 276 C306 290 306 320 316 350Z", "#c2baab", "#a69e8d", "#857c6a", line("M110 296 l24 12 l-6 28 M230 290 l18 24 M160 306 h34", 3, "#8c826c"))}
<g transform="translate(27 38) scale(.86)">{wing("wf", [(232, 178, 11), (284, 120, 9), (350, 80, 6), (436, 38, 2)], (84, 28), (44, 40), 20, 13, FAR_FEATHERS, FAR_FEATHERS, STONE_FAR)}
{feathers(136, 232, 148, 190, 6, 56, 14)}{shank("lf", (196, 222), (206, 244), (208, 272), 13, STONE_FAR, DARK, 1.300)}
{puff(BODY, STONE, 5, f'<path d="{tube((150, 252, 8), (206, 224, 18), (252, 180, 12), (274, 146, 6))}" fill="{CREAM}"/>')}{shank("l", (176, 230), (188, 250), (184, 275), 15, STONE, MARK, 1.300)}
{wing("w", [(216, 184, 15), (164, 122, 11), (96, 84, 7), (12, 48, 2)], (96, 150), (60, 48), 22, 15)}
{at(266, 128, -4, shaded("jaw", "M2 12 C40 14 80 14 112 14 C114 20 104 23 92 23 C60 27 24 26 -4 22Z", "#968b75", "#857b67", "#665d4b") + fangs([(24 + i * 12, 15, -7 if i % 2 else -5) for i in range(7)], w=2.4) + shaded("bill", "M4 -18 C40 -18 90 -10 122 2 C126 10 122 18 116 18 C112 10 80 10 40 11 C24 12 8 12 0 12Z", *HORN, line("M10 -4 C46 -4 80 0 108 6", 2, "#968b75")) + fangs([(30 + i * 12, 10, 8 if i % 2 else 5) for i in range(7)], w=2.4) + shaded("head", "M-24 -2 C-26 -24 -4 -32 10 -22 C18 -14 18 6 8 14 C-4 20 -22 16 -24 -2Z", *STONE) + eye(-2, -8, 5))}</g>"""
save(__file__, ART)
