"""Elasmosaurus: a neck longer than body and tail together, a tiny head, four wing-like flippers."""
from _reptile import *

BODY = [(8, 246, 3), (36, 240, 9), (70, 232, 21), (110, 222, 33), (152, 210, 31), (190, 192, 20), (224, 166, 14), (258, 134, 11), (294, 108, 10), (332, 98, 9), (362, 106, 9)]
HEAD = "M-14 -9 C-2 -17 16 -16 30 -10 C44 -6 56 -1 57 5 C55 10 46 10 36 10 C22 11 6 13 -4 12 C-16 9 -20 -2 -14 -9Z"
ART = f"""{sea(30)}{"".join(fish(f"s{i}", x, y, 18, .5) for i, (x, y) in enumerate(((396, 186), (356, 206), (412, 226), (372, 246), (326, 232))))}
{flipper("ff", 156, 224, 62, 1.0, STONE_FAR)}{flipper("hf", 90, 240, 96, .8, STONE_FAR)}
{trunk("body", BODY, marks=stripe(BODY, .7, 11, MARK), low=1.0)}
{flipper("f", 136, 232, 98, 1.15)}{flipper("h", 68, 240, 130, .9)}
{at(368, 104, 18, shaded("head", HEAD, *STONE) + line("M56 5 C42 5 28 6 14 8", 2) + teeth(54, 5, 26, 6, 6, 6) + teeth(50, 6, 28, 7, 5, -4) + eye(16, -4, 4) + '<ellipse cx="38" cy="-4" rx="2" ry="1.200" fill="#2f2a1e"/>', 1.12)}"""
save(__file__, ART)
