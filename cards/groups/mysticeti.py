"""Humpback whale breaching: wing-long flippers, pleated throat, bumps on the snout."""
from _mammal import *

HIDE = fur("#4a5c70")
WHITE = "#f1efe9"
wave = lambda y, c, o=0: f'<path d="M-20 {y} ' + " ".join(f"q28 {-9 if (i + o) % 2 else 9} 56 0" for i in range(9)) + f' V340 H-20Z" fill="{c}"/>'
drops = "".join(f'<path d="M{x} {y} q-6 10 0 14 q6 -4 0 -14Z" fill="#a9d8dc" transform="rotate({a} {x} {y})"/>' for x, y, a in ((96, 196, 40), (74, 214, 60), (120, 172, 20), (322, 212, -30), (346, 196, -50), (300, 190, -20), (366, 222, -60)))
splash = lambda c, h: f'<path d="M66 268 C74 {250 - h} 88 {244 - h} 92 {262 - h} C104 {216 - h} 122 {216 - h} 126 {254 - h} C150 {232 - h} 240 {236 - h} 262 {256 - h} C270 {216 - h} 290 {214 - h} 298 {252 - h} C312 {226 - h} 330 {236 - h} 340 270Z" fill="{c}"/>'
pleats = line("".join(f"M{x} {y} C{x + 18} {y + 40} {x + 16} {y + 90} {x - 14} {y + 150} " for x, y in ((238, 74), (252, 82), (264, 94), (274, 108))), 3, "#b5b9ba")
ART = f"""{wave(236, "#a9d8dc")}{splash("#c9e8ea", 14)}
{at(148, 196, 158, shaded("f2", "M-10 -12 C20 -20 66 -14 102 6 C110 14 100 20 90 18 C60 16 20 20 -10 14Z", *far(HIDE)))}
{shaded("body", "M112 310 C108 240 124 160 168 100 C196 62 236 34 268 24 C286 20 296 32 292 46 C300 96 294 180 262 310Z", *HIDE, f'<path d="M292 40 C256 56 226 84 212 130 C198 190 206 260 214 320 H310 V40Z" fill="{WHITE}"/>' + pleats)}
<path d="M290 42 C258 54 230 76 212 110" fill="none" stroke="#22303e" stroke-width="3.400" stroke-linecap="round"/>{spots([(270, 32, 3.500), (254, 42, 3.500), (238, 52, 3.500), (222, 64, 3.500), (250, 56, 3), (232, 70, 3)], "#6d7f92")}
{look(198, 116, 4.600, "#1c1614", "#7f90a0")}{at(204, 178, 16, shaded("f1", "M-14 -14 C16 -26 70 -22 122 2 C132 10 122 20 110 18 C74 14 26 26 -12 16Z", *HIDE, f'<path d="M10 30 C50 6 90 4 130 14 V34 H10Z" fill="{WHITE}"/>'))}
{drops}{splash("#e6f5f5", -8)}{wave(264, "#6fb0bf", 1)}{line("M30 288 h50 M150 296 h70 M330 290 h60 M250 316 h60", 3, "#a9d8dc")}"""
save(__file__, ART)
