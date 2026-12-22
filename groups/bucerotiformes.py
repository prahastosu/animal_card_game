"""Great hornbill on a bough: yellow casque like a helmet, neck stretched toward a fig."""
from _feather import *

YOLK = fur("#f0b83c")
ART = f"""{bough(248, 230)}{line("M448 60 C410 70 396 90 396 116", 5, "#7a5a3c")}{leaf(420, 66, 150, 1.1)}{leaf(404, 88, 60, .8)}<circle cx="396" cy="128" r="13" fill="#a83a5c"/><circle cx="391" cy="123" r="4" fill="#d9708c"/><circle cx="424" cy="98" r="11" fill="#a83a5c"/>
{feathers(100, 224, 144, 164, 4, 88, 19, ("#f7f4ee", "#ddd6ca"))}{line("M62 238 L80 263 M46 247 L64 272", 11, "#26242b")}
{shank("lf", (186, 214), (198, 230), (206, 252), 13, far(SNOW), "#6b7068", 1.3, True)}
{shaded("body", tube((104, 220, 14), (140, 200, 34), (188, 168, 44), (226, 136, 32)), *INKS, '<path d="M96 230 C130 236 170 226 206 204 V260 H96Z" fill="#f7f4ee"/>')}
{shank("l", (160, 220), (168, 236), (166, 254), 15, SNOW, "#858b80", 1.3, True)}
{folded("w", 212, 154, -28, 136, 64, INKS, INKS, 5, 2, '<path d="M-70 -34 C-62 -10 -62 10 -70 34 L-82 30 C-74 8 -74 -10 -84 -28Z" fill="#f5e6b0"/>')}
{shaded("neck", tube((214, 144, 28), (240, 112, 18), (256, 86, 18)), *fur("#f5e2a8"), '<path d="M190 130 L236 148 L220 190 H180Z" fill="#26242b"/>')}
{at(268, 74, 8, shaded("bl", "M14 10 C50 16 90 26 110 48 C80 44 40 34 10 24Z", *far(YOLK)) + shaded("bu", "M12 -16 C56 -18 104 4 120 48 C104 32 60 20 12 14Z", *YOLK) + shaded("casque", "M-14 -14 C-18 -38 10 -46 40 -38 C56 -33 60 -20 56 -4 C40 -10 20 -10 4 -6Z", *fur("#f5cc4c"), '<path d="M38 -50 H80 V0 H46Z" fill="#2f2d33"/>') + shaded("head", "M-26 6 C-28 -16 -6 -24 12 -18 C24 -12 26 6 18 16 C4 24 -22 22 -26 6Z", *INKS) + look(8, -4, 5, "#d9372a", "#1b1a1f") + line("M4 5 l1 -4 M8 4 l0 -3", 1.6, "#5c5a60"))}"""
save(__file__, ART)
