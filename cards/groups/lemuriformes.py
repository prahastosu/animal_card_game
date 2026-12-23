"""Ring-tailed lemur strolling with its tail held up like a flag; black mask, orange eyes."""
from _mammal import *

FUR = fur("#a6a19c")
WHITE = "#f7f3ec"
BODY = [(134, 196, 28), (170, 182, 36), (218, 184, 34), (258, 178, 28), (280, 166, 21)]
TAIL = [(124, 186, 11), (92, 160, 14), (74, 112, 15), (86, 62, 15), (120, 34, 14), (152, 46, 8)]
HEAD = "M-28 -16 C-20 -38 6 -40 24 -28 C40 -18 60 -4 66 4 C66 14 54 18 42 18 C24 24 -8 28 -24 16 C-34 6 -34 -4 -28 -16Z"
ART = f"""{ground(**SAVANNA)}
{tailed("tail", TAIL, fur(WHITE, .5, .16), rings(TAIL, 7, 4, "#2b2523", 2))}
{paw("hf", [(172, 198), (204, 232), (182, 262), (192, 288)], 16, far(FUR), end=far(fur("#4a4340")))}{paw("af", [(268, 190), (292, 236), (296, 287)], 13, far(FUR), end=far(fur("#4a4340")))}
{trunk("body", BODY, FUR, WHITE, '<path d="M110 160 C150 140 190 150 206 158 C180 176 140 190 112 186Z" fill="#b79f86"/>')}
{paw("h", [(148, 198), (186, 238), (150, 266), (160, 291)], 24, FUR, end=fur("#4a4340"))}{paw("a", [(248, 194), (270, 242), (262, 291)], 17, FUR, end=fur("#4a4340"))}
{at(296, 150, 0, ear("e2", 10, -26, 20, 12, 24, fur(WHITE, .5, .16), "#d9cfc4", .3) + shaded("head", HEAD, *fur(WHITE, .5, .16), '<path d="M-30 -30 C-14 -46 14 -42 26 -26 C10 -30 -10 -28 -26 -10Z" fill="#6f6966"/><ellipse cx="20" cy="-9" rx="15" ry="13" fill="#2b2523"/><path d="M44 -14 C52 -4 52 10 44 24 H80 V-14Z" fill="#2b2523"/>') + ear("e", -14, -24, -24, 14, 28, fur(WHITE, .5, .16), "#d9cfc4", .3) + look(21, -9, 7, "#ee8a24", "#1c1512") + nose(63, 2, 5.500, "#120d0b") + line("M58 13 C48 16 40 16 30 13", 2, "#8a817a"), 1.12)}"""
save(__file__, ART)
