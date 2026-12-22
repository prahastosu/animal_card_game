"""Sea otter floating on its back, cracking a sea urchin on its chest."""
from math import tau

from _mammal import *

FUR = fur("#7a4f34")
FACE = fur("#dcc2a0")
URCHIN = "".join(line(f"M0 0 L{25 * cos(i * tau / 16):.1f} {25 * sin(i * tau / 16):.1f}", 3, "#5b3a70") for i in range(16)) + '<circle r="15" fill="#7d5396"/><circle cx="-4" cy="-5" r="6" fill="#a27fb8"/>'
wave = lambda y, c, o=0: f'<path d="M-20 {y} ' + " ".join(f"q28 {-9 if (i + o) % 2 else 9} 56 0" for i in range(9)) + f' V340 H-20Z" fill="{c}"/>'
KELP = "".join(leaf(x, y, a, 1.1, "#8a8a3a", "#66662a") for x, y, a in ((40, 296, 20), (66, 312, -10), (24, 318, 0), (396, 306, 30), (372, 318, 0)))
ART = f"""{wave(196, "#a9d8dc")}
{shaded("tail", tube((108, 214, 24), (62, 218, 19), (22, 206, 12)), *far(FUR))}
{shaded("body", tube((106, 208, 38), (160, 212, 50), (226, 210, 52), (280, 194, 42), (306, 176, 34)), *FUR, '<path d="M80 150 C160 150 250 160 320 140 L330 170 C260 190 160 180 90 190Z" fill="#94674a"/>')}
{at(114, 176, -78, shaded("f1", "M-14 -10 C4 -18 34 -18 50 -10 C46 -4 54 0 46 6 C50 12 38 16 28 14 C10 16 -8 14 -14 8Z", *far(FUR), line("M20 -10 L42 -8 M20 2 L42 4", 2.400, "#3f2618")))}{at(88, 184, -112, shaded("f2", "M-14 -10 C4 -18 34 -18 50 -10 C46 -4 54 0 46 6 C50 12 38 16 28 14 C10 16 -8 14 -14 8Z", *FUR, line("M20 -10 L42 -8 M20 2 L42 4", 2.400, "#4f3220")))}
{shaded("a2", tube((276, 168, 15), (250, 140, 11), (226, 140, 9)), *far(FUR))}{at(210, 140, 0, URCHIN)}{shaded("a1", tube((268, 186, 20), (226, 178, 13), (204, 158, 10)), *FUR)}{line("M200 152 l-5 -5 M205 149 l-3 -6 M210 149 l1 -6", 4, "#4f3220")}
{at(322, 134, -24, ear("e1", -36, -18, -60, 7, 10, FUR, "#5a3824") + ear("e2", 32, -30, 40, 7, 10, FUR, "#5a3824") + shaded("head", "M0 -48 C28 -48 44 -28 44 -4 C44 24 24 42 0 42 C-24 42 -46 24 -46 -4 C-46 -30 -28 -48 0 -48Z", *FACE) + look(-20, -8, 5.200, "#1c120d", "#1c120d") + look(16, -8, 5.200, "#1c120d", "#1c120d") + '<path d="M-22 14 C-22 2 -10 0 -2 6 C6 0 18 2 18 14 C18 24 6 26 -2 20 C-10 26 -22 24 -22 14Z" fill="#f3e4cb"/>' + '<path d="M-11 0 Q-2 -7 7 0 Q6 9 -2 12 Q-10 9 -11 0Z" fill="#2a1c17"/>' + line("M-2 12 V18 M-10 24 Q-2 30 6 24", 2.200, "#6b4a34") + whiskers(12, 12, 26, "#fffaf0") + whiskers(-16, 12, 26, "#fffaf0", True), 1.04)}
{wave(240, "#6fb0bf", 1)}{KELP}{line("M150 262 h50 M250 276 h60 M60 268 h30 M340 258 h36", 3, "#a9d8dc")}"""
save(__file__, ART)
