"""Horseshoe crab ploughing up the beach at high tide: a helmet, a hinge and a spike."""
from _bug import *

BROWN = fur("#8a6a3c")
half = "".join(f'<path d="M{x} {y - 6} L{x + 20} {y + 6} L{x - 2} {y + 7}Z" fill="#5f4626"/>' for x, y in ((57, 24), (52, 38), (46, 52), (39, 66), (31, 79)))
ART = f"""{floor(SANDY)}<path d="M0 0 H448 V34 C400 58 340 30 280 46 C200 66 140 28 70 48 C40 56 16 50 0 44Z" fill="#8fc8d4"/><path d="M448 34 C400 58 340 30 280 46 C200 66 140 28 70 48 C40 56 16 50 0 44" fill="none" stroke="#fff" stroke-width="7"/>
{line("M20 330 C60 300 92 278 120 262 M56 344 C90 318 118 298 140 284", 6, "#cdb272")}{at(256, 164, 48, f'''{shaded("tail", "M-9 76 L9 76 L3 196 L0 206 L-3 196Z", *BROWN)}{flip(half)}
{shaded("rear", "M-56 0 L56 0 C60 40 40 74 18 92 L0 84 L-18 92 C-40 74 -60 40 -56 0Z", *BROWN, line("M0 0 V80 M-18 24 l-4 6 M18 24 l4 6 M-16 44 l-4 6 M16 44 l4 6 M-14 62 l-4 6 M14 62 l4 6", 4, BROWN[2]))}
{shaded("shell", "M-92 32 C-104 -50 -58 -112 0 -112 C58 -112 104 -50 92 32 C80 12 62 4 50 8 C20 18 -20 18 -50 8 C-62 4 -80 12 -92 32Z", *BROWN, line("M0 -84 V6 M-44 -60 C-54 -36 -54 -14 -46 4 M44 -60 C54 -36 54 -14 46 4", 4, BROWN[2]) + shine("M-78 -28 C-74 -66 -48 -94 -18 -100", 7, .3))}
{facet(-52, -34, 6, 11, "#2b2014", 10)}{facet(52, -34, 6, 11, "#2b2014", -10)}''')}"""
save(__file__, ART)
