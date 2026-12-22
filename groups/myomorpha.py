"""House mouse nibbling a grain of wheat: dish ears, bead eyes, tail as long as its body."""
from _mammal import *

FUR = fur("#94857a")
SKIN = fur("#eaa9a4")
BODY = [(150, 240, 44), (182, 214, 54), (228, 200, 45), (264, 182, 32)]
TAIL = [(118, 262, 9), (78, 280, 7), (38, 262, 6), (30, 214, 5), (58, 178, 4), (92, 186, 2.500)]
HEAD = "M-34 -16 C-24 -40 8 -40 28 -28 C50 -16 74 0 82 12 C80 22 66 24 52 24 C26 30 -10 34 -28 20 C-40 8 -40 -4 -34 -16Z"
grain = lambda n, x, y, a, s=1.0: at(x, y, a, shaded(n, "M-22 0 C-16 -12 14 -12 22 0 C14 12 -16 12 -22 0Z", *fur("#e3b04b"), line("M-16 2 H16", 2, "#b07f28")), s)
STALK = line("M418 300 C414 240 408 170 392 110", 4, "#c79a3e") + "".join(at(x, y, a, '<path d="M0 0 C6 -10 20 -12 28 -4 C22 6 8 8 0 0Z" fill="#e3b04b"/>') for x, y, a in ((400, 150, -40), (396, 132, -46), (392, 114, -60), (400, 150, -150), (396, 132, -146), (392, 114, -130), (404, 168, -36), (404, 168, -152)))
ART = f"""{ground(**SAVANNA)}{STALK}{grain("g2", 356, 294, 8, .8)}{grain("g3", 332, 302, -10, .7)}
{tailed("tail", TAIL, SKIN, rings(TAIL, 3, 1, "#cf8a86"))}
{shaded("fa", tube((272, 208, 11), (302, 222, 8), (318, 210, 6)), *far(FUR))}{trunk("body", BODY, FUR, "#efe2d2", low=1.0)}
{shaded("h", tube((166, 246, 36), (204, 264, 24), (190, 284, 13)), *FUR)}{at(178, 297, 0, '<path d="M-10 1 C-10 -12 10 -16 34 -13 C54 -12 66 -8 68 -3 C68 1 64 2 58 2Z" fill="#eaa9a4"/>' + line("M50 -3 h14 M46 -8 h14", 1.800, "#c47d78"))}
{grain("g1", 328, 210, -14, 1.0)}{shaded("a", tube((252, 210, 15), (284, 236, 10), (312, 222, 7)), *FUR)}{hand(314, 218, -24, .7, SKIN)}{hand(332, 200, 30, .5, SKIN)}
{at(292, 158, 6, ear("e2", 14, -26, 18, 23, 44, FUR, "#e7a59c") + shaded("head", HEAD, *FUR, '<path d="M4 16 C30 2 60 6 86 12 V38 H-8Z" fill="#efe2d2"/>') + ear("e", -16, -22, -20, 27, 52, FUR, "#f0b9b0") + look(34, -9, 6.500, "#17100c", "#17100c") + nose(80, 10, 5.500, "#e2808a") + line("M76 18 Q66 24 56 21", 2, "#7a6a60") + whiskers(62, 12, 36, "#6b5a50"), 1.04)}"""
save(__file__, ART)
