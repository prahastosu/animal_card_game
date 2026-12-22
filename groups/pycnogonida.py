"""Sea spider striding over the cold sea floor: almost no body, all legs."""
from _bug import *

GOLD = fur("#e8963c")
half = legs([[(8, -34), (62, -84), (104, -52), (142, -120)], [(9, -12), (76, -34), (124, 2), (180, -42)], [(9, 12), (76, 36), (122, 14), (176, 74)], [(7, 34), (58, 80), (104, 62), (138, 132)]], 12, GOLD) + legs([[(5, -46), (20, -72), (10, -92)]], 6, GOLD)
ART = f"""{floor(("#5f8fa8", "#4f7d96", "#86b0c4"))}{at(66, 60, 0, "".join(at(0, 0, a, '<path d="M0 -9 L34 0 L0 9Z" fill="#e0705c"/>') for a in range(0, 360, 72)) + '<circle r="11" fill="#e0705c"/>')}{at(390, 276, 30, "".join(at(0, 0, a, '<path d="M0 -7 L26 0 L0 7Z" fill="#f0b8a0"/>') for a in range(0, 360, 72)) + '<circle r="8" fill="#f0b8a0"/>')}
{at(224, 168, 14, f'''{flip(half)}{shaded("nose", tube((0, -48, 8), (0, -70, 10), (0, -84, 5)), *GOLD)}{shaded("body", tube((0, -46, 13), (0, 0, 15), (0, 36, 11), (0, 62, 4)), *GOLD, line("M-16 -22 h32 M-16 0 h32 M-16 22 h32", 3.4, GOLD[2]))}<g fill="#3a2010"><circle cx="-4" cy="-42" r="3"/><circle cx="4" cy="-42" r="3"/></g>''', .92)}"""
save(__file__, ART)
