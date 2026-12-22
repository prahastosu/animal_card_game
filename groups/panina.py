"""Chimpanzee fishing for termites with a twig: a tool user, with big ears and a bare face."""
from _mammal import *

FUR = ("#665a58", "#372e2e", "#201a1b")
SKIN = fur("#d9a488")
DUSK = fur("#6b5550")
BODY = [(138, 244, 48), (162, 204, 52), (196, 164, 44), (218, 138, 30)]
MOUND = shaded("mound", "M322 350 C326 290 340 226 368 196 C384 180 404 188 414 212 C430 244 440 300 446 350Z", "#d08a5c", "#b56c40", "#85492a", '<ellipse cx="372" cy="226" rx="6" ry="8" fill="#6b3820"/><ellipse cx="400" cy="250" rx="6" ry="8" fill="#6b3820"/><ellipse cx="364" cy="282" rx="6" ry="8" fill="#6b3820"/>')
ART = f"""{ground(**{**SAVANNA, "tufts": ((22, 30, -7), (36, 42, 4), (50, 26, 9))})}{MOUND}
{shaded("fa", tube((222, 170, 18), (266, 222, 13), (258, 276, 10)), *far(FUR))}{hand(260, 284, 60, .9, far(DUSK))}
{shaded("l2", tube((160, 250, 28), (236, 232, 19), (244, 282, 12)), *far(FUR))}{hand(252, 292, 6, 1, far(DUSK))}
{shaded("body", tube(*BODY), *FUR)}
{shaded("l1", tube((146, 256, 38), (218, 238, 25), (214, 284, 14)), *FUR)}{hand(224, 294, 6, 1.1, DUSK)}
{line("M300 182 L372 226", 3.500, "#8f9c4a")}{shaded("a", tube((196, 162, 25), (240, 212, 16), (296, 184, 11)), *FUR)}{hand(298, 182, 0, .95, DUSK)}
{at(238, 100, 0, shaded("head", "M-6 -52 C24 -54 44 -34 44 -10 C56 2 62 18 54 30 C42 44 16 42 0 38 C-28 36 -42 16 -42 -10 C-42 -36 -28 -50 -6 -52Z", *FUR, '<path d="M8 -26 C26 -36 44 -26 44 -10 C58 2 62 20 52 32 C36 42 12 36 6 20 C0 4 0 -18 8 -26Z" fill="#d9a488"/><path d="M14 10 C28 0 48 0 58 14 C60 32 40 42 20 34Z" fill="#e8bfa4"/>') + ear("e", -18, 2, -64, 15, 22, SKIN, "#b87f68") + line("M10 -21 Q26 -30 43 -18", 5, "#a87560") + look(20, -10, 4.800, "#7a4322", "#2a1c18") + look(37, -9, 4.200, "#7a4322", "#2a1c18") + '<path d="M33 5 q3 5 7 0" fill="none" stroke="#7a4a3a" stroke-width="2.600" stroke-linecap="round"/>' + line("M20 23 Q38 32 54 20", 2.600, "#7a4a3a"), 1.08)}"""
save(__file__, ART)
