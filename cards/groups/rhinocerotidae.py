"""White rhino striding with its head low: wide square lip, long front horn, thick straight legs."""
from _mammal import *

HIDE = fur("#9a9a9c")
NAIL = "#cfc8bd"
HORNS = fur("#c9bfae")
BODY = [(84, 150, 42), (134, 146, 58), (200, 156, 60), (258, 146, 58), (296, 160, 42)]
ART = f"""{ground(**SAVANNA)}
{tailed("tail", [(56, 130, 6), (34, 118, 5), (16, 126, 4)], HIDE)}{line("M18 126 l-14 -2 M18 127 l-12 6 M18 128 l-8 12", 3, "#4a4648")}
{pillar("hf", [(118, 176), (94, 226), (70, 286)], 32, far(HIDE), NAIL)}{pillar("af", [(284, 176), (308, 226), (318, 286)], 30, far(HIDE), NAIL)}
{trunk("body", BODY, HIDE, "#aeadac", line("M150 96 C138 128 142 168 154 204 M238 92 C252 126 250 166 240 202", 3.400, "#737376"))}
{pillar("h", [(116, 164), (134, 218), (132, 287)], 42, HIDE, NAIL)}{pillar("a", [(262, 166), (256, 222), (244, 287)], 36, HIDE, NAIL, line("M236 216 q18 10 38 2", 3, "#737376"))}
{at(334, 176, 22, ear("e2", -22, -30, 0, 9, 24, far(HIDE), "#6b6567", .5) + curved("h2", [(36, -22, 9), (38, -36, 6), (36, -48, 1.500)], HORNS) + curved("h1", [(66, -12, 13), (76, -40, 9), (76, -66, 5), (70, -86, 1)], HORNS) + shaded("head", "M-46 -14 C-42 -40 -12 -44 10 -32 C30 -22 48 -22 66 -16 C80 -10 84 8 78 24 C74 34 54 34 40 28 C20 30 -4 40 -26 34 C-46 26 -50 4 -46 -14Z", *HIDE, '<path d="M60 -24 C54 -4 56 12 66 40 H100 V-24Z" fill="#87878a"/>' + line("M-10 6 q8 14 0 26 M-24 0 q8 18 0 34", 3, "#737376")) + ear("e", -34, -26, -22, 10, 27, HIDE, "#6b6567", .5) + look(18, -14, 4.200, "#2c1c12", "#5e5e62") + '<ellipse cx="71" cy="4" rx="4.500" ry="3" fill="#4a484a" transform="rotate(50 71 4)"/>' + line("M78 24 C66 24 56 22 48 18", 2.600, "#59595c"), 1.04)}"""
save(__file__, ART)
