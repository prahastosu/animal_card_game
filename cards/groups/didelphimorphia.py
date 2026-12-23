"""Virginia opossum mother carrying her babies on her back: white face, black ears, bare pink tail."""
from _mammal import *

FUR = fur("#a9a39c")
BODY = [(100, 220, 24), (138, 208, 38), (192, 204, 40), (244, 200, 34), (278, 190, 25)]
HEAD = "M-28 -18 C-16 -36 10 -36 30 -24 C52 -14 78 -4 86 6 C88 14 80 18 70 17 C46 18 20 26 -4 24 C-28 20 -36 0 -28 -18Z"
TAIL = [(102, 220, 11), (66, 232, 8), (34, 218, 7), (26, 186, 6), (46, 166, 5), (62, 180, 4)]


def baby(i, x, y, rot, s):
    return at(x, y, rot, tailed(f"bt{i}", [(-14, 4, 3), (-26, 8, 2.4), (-34, 0, 1.800)], fur("#e7a9a2")) + f'<ellipse cx="0" cy="4" rx="19" ry="14" fill="#8d8780"/><ellipse cx="0" cy="1" rx="18" ry="11" fill="#b9b3ab"/>' + ear(f"be{i}", 10, -8, -10, 5, 9, fur("#3b3430"), None) + '<path d="M6 -8 C16 -14 30 -4 38 2 C34 8 18 10 8 8Z" fill="#fdf7ee"/><circle cx="22" cy="-2" r="2.600" fill="#1c1512"/><circle cx="37" cy="2" r="2.400" fill="#e08a94"/>', s)


ART = f"""{ground(**MEADOW)}
{tailed("tail", TAIL, fur("#e7a9a2"), rings(TAIL, 3, 1, "#c98078", 6))}
{paw("hf", [(146, 224), (168, 250), (160, 286)], 15, far(fur("#4a403a")), end=far(fur("#e7a9a2")))}{paw("af", [(262, 212), (286, 240), (290, 285)], 14, far(fur("#4a403a")), end=far(fur("#e7a9a2")))}
{baby(1, 118, 164, -16, 1.15)}{baby(2, 176, 150, 0, 1.2)}{baby(3, 230, 154, 8, 1.1)}
{trunk("body", BODY, FUR, "#efe9de")}
{paw("h", [(120, 222), (146, 254), (128, 288)], 20, fur("#5a4f48"), end=fur("#e7a9a2"))}{paw("a", [(238, 214), (262, 246), (250, 288)], 18, fur("#5a4f48"), end=fur("#e7a9a2"))}
{at(296, 180, 6, ear("e2", 2, -28, 4, 11, 19, fur("#2f2926"), None) + shaded("head", HEAD, "#ffffff", "#fbf4e9", "#d9cbb8", '<path d="M10 -26 C26 -26 44 -14 48 -2 C36 0 20 -4 10 -26Z" fill="#c9bfb4"/>') + ear("e", -16, -22, -26, 13, 22, fur("#2f2926"), "#5a4b48") + look(30, -7, 5.400, "#1c1512", "#1c1512") + nose(84, 6, 6, "#e08a94") + line("M80 14 C62 14 46 16 34 18", 2, "#a08c7c") + whiskers(66, 6, 26, "#8d8076"), 1.08)}"""
save(__file__, ART)
