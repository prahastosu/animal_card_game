"""Amargasaurus: a double row of long spines bristling from the neck."""
from _dinosaur import *

BODY = [(8, 214, 3), (54, 206, 10), (102, 194, 22), (152, 184, 44), (208, 180, 48), (254, 164, 32), (288, 136, 18), (318, 112, 13), (344, 102, 12)]
HEAD = "M-14 -12 C-2 -24 18 -22 32 -15 C48 -10 60 -4 64 3 C67 11 61 15 53 15 C36 16 18 18 3 17 C-12 14 -20 0 -14 -12Z"
edge = back(BODY, 38, -3, 4)
sizes = [22, 34, 48, 60, 68, 68, 62, 52, 40]
near = "".join(at(x, y, a + 10, f'<path d="M-6 -5 Q{s * .5:.0f} -9 {s} -8 Q{s * .5:.0f} 3 -6 6Z" fill="#665d4b"/><path d="M-4 -3 Q{s * .5:.0f} -7 {s} -8 Q{s * .5:.0f} -2 -4 1Z" fill="#b7ad97"/>') for (x, y, a), s in zip(edge, sizes))
far = "".join(at(x + 9, y - 1, a + 14, f'<path d="M-6 -5 Q{s * .5:.0f} -9 {s * .95:.0f} -8 Q{s * .5:.0f} 3 -6 6Z" fill="#8c826c"/>') for (x, y, a), s in zip(edge, sizes))
ART = f"""{ground()}
{column("hf", (172, 200), (188, 248), (180, 291), 25, far=True)}{column("ff", (256, 190), (270, 244), (264, 292), 19, far=True)}
{far}{near}{body("body", BODY, spots([(80, 186, 5), (106, 178, 6), (130, 166, 7), (180, 142, 8), (206, 142, 8), (190, 164, 7), (230, 150, 7), (222, 172, 7), (254, 150, 6)]))}
{column("h", (140, 200), (156, 246), (142, 293), 33)}{column("f", (226, 198), (236, 248), (230, 294), 24)}
{at(348, 98, 16, shaded("head", HEAD, *STONE) + line("M60 11 C46 11 34 12 24 13") + eye(17, -6, 5) + '<ellipse cx="50" cy="-2" rx="2.600" ry="1.600" fill="#2f2a1e"/>', 1)}"""
save(__file__, ART)
