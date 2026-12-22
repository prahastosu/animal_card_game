"""Dromedary resting on the sand, legs folded under, one hump, heavy eyelids."""
from _mammal import *

FUR = fur("#c99a5a")
BROWN = "#8a5f30"
BODY = [(76, 232, 32), (108, 220, 42), (136, 200, 58), (164, 186, 71), (194, 200, 59), (224, 216, 46), (258, 220, 37)]
NECK = [(248, 222, 34), (294, 220, 25), (322, 184, 19), (326, 132, 16), (330, 100, 15)]
ART = f"""{ground(**{**SAND, "tufts": ()})}<circle cx="70" cy="62" r="28" fill="#f6cf6a"/>
{tailed("tail", [(56, 226, 7), (36, 250, 5), (34, 272, 7), (32, 286, 3)], FUR)}
{shaded("af", tube((262, 238, 17), (314, 276, 12), (260, 290, 8)), *far(FUR))}
{shaded("body", tube(*BODY), *FUR, f'<path d="M116 124 C140 88 186 88 206 128 C186 140 140 142 116 124Z" fill="{BROWN}" fill-opacity=".55"/>')}
{shaded("neck", tube(*NECK), *FUR, stripe(NECK, -.8, 13, "#a87a40"))}
{shaded("h", tube((106, 232, 38), (174, 268, 22), (108, 288, 11)), *FUR)}{shaded("a", tube((236, 236, 26), (288, 276, 14), (224, 291, 9)), *FUR)}<ellipse cx="292" cy="282" rx="10" ry="7" fill="{BROWN}"/>
{at(338, 82, 4, ear("e2", -18, -20, 0, 6, 13, far(FUR), BROWN) + shaded("head", "M-32 -8 C-28 -28 -8 -32 8 -24 C24 -18 44 -20 58 -14 C70 -8 70 6 64 14 C56 22 44 22 32 18 C14 22 -6 26 -20 20 C-34 14 -36 2 -32 -8Z", *FUR, '<path d="M42 -24 C38 -8 42 8 48 26 H80 V-24Z" fill="#dbb47c"/>') + ear("e", -26, -16, -24, 7, 14, FUR, BROWN) + look(8, -10, 5, "#3a2414", BROWN) + '<path d="M0 -10 C2 -20 16 -20 18 -9 C12 -13 6 -13 0 -10Z" fill="#c99a5a"/>' + line("M0 -10 C6 -14 12 -14 19 -8 M16 -10 l5 -4 M18 -7 l6 -2", 2.200, "#4a2e18") + line("M56 -6 q6 0 7 5", 2.600, "#5a3a20") + line("M64 9 C54 12 44 11 36 6", 2.400, "#5a3a20"), 1.06)}"""
save(__file__, ART)
