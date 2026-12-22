"""Secretarybird stamping on a snake: eagle on crane's legs, quill crest, black breeches."""
from _feather import *

ASH = fur("#aab2b8")
BODY = [(104, 128, 14), (144, 120, 33), (194, 118, 38), (234, 100, 26)]
SNAKE = [(268, 290, 3), (296, 284, 6), (320, 294, 7), (346, 286, 7), (366, 294, 7), (388, 280, 6), (392, 252, 6), (376, 236, 7)]
ART = f"""{ground(**SAVANNA)}
{shaded("snake", tube(*SNAKE), *fur("#8f9a3c"), dots(SNAKE, 4, 3, "#4f5a1e", 0, 4))}{line("M366 230 l-14 -4 l-6 -5 M352 226 l-7 3", 2.200, "#d9472e")}<circle cx="374" cy="232" r="2.200" fill="#1c1410"/>
<g transform="translate(66 44) scale(.85)">{shaded("lf", tube(*bones([(198, 140, 21), (252, 172, 12), (284, 206, 6)])), *far(INKS))}{line("M280 202 L318 268", 8, "#d99a84")}<circle cx="281" cy="203" r="6" fill="#d99a84"/>{line("M318 268 l22 6 M318 268 l14 14 M318 268 l-10 12", 7, "#d99a84")}
{feathers(108, 130, 138, 160, 3, 132, 12, ("#8f989f", "#aab2b8"))}{feathers(110, 128, 150, 180, 5, 58, 16, ("#2f2d33", "#454249"))}
{shaded("body", tube(*BODY), *ASH)}
{shaded("l", tube(*bones([(168, 142, 25), (196, 184, 14), (184, 216, 7)])), *INKS)}{line("M184 214 L172 286", 8, "#e8ac94")}<circle cx="184" cy="214" r="6.500" fill="#e8ac94"/>{line("M172 288 l24 3 M172 288 l18 9 M172 288 l-15 6", 7, "#e8ac94")}
{folded("w", 224, 108, -10, 142, 64, fur("#b9c0c5"), INKS, 5, 2)}
{shaded("neck", tube((224, 104, 24), (254, 80, 15), (268, 54, 14)), *ASH)}
{at(280, 46, 14, "".join(plume(-12, -8, 196 + i * 13, 58 - (i % 2) * 14, 8, "#26242b") for i in range(6)) + shaded("bill", "M16 -9 C32 -12 44 -4 44 10 C44 16 40 16 37 10 C30 8 22 10 14 9Z", *fur("#8a949c")) + shaded("head", "M-24 6 C-26 -16 -4 -24 12 -18 C24 -12 24 4 16 13 C2 20 -20 20 -24 6Z", *fur("#c4cace"), '<path d="M-2 -10 C10 -16 26 -8 28 8 H10 C2 4 -4 -4 -2 -10Z" fill="#e8742c"/>') + look(8, -4, 4.800, "#5a3418", "#a8481c") + line("M-1 -13 L16 -10", 3, "#8a949c"))}</g>"""
save(__file__, ART)
