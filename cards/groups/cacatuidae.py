"""Sulphur-crested cockatoo cracking a nut in its beak, yellow crest fanned."""
from _feather import *

YEL = fur("#f7d02c")
SOOTY = "#6b6a70"
ART = f"""{bough(268, 262)}{leaf(60, 278, -130, 1)}{leaf(396, 272, -40, 1.1)}
{feathers(168, 246, 104, 128, 5, 72, 18, ("#f3eee4", "#ddd6ca"))}{shaded("body", tube((164, 244, 20), (178, 208, 41), (202, 162, 48), (222, 118, 34)), *SNOW)}
{shank("lf", (212, 226), (226, 250), (228, 275), 16, far(SNOW), SOOTY, 1.35, True)}{shank("l", (186, 234), (196, 254), (190, 276), 18, SNOW, SOOTY, 1.35, True)}
{folded("w", 196, 146, -56, 136, 62, fur("#f3eee4"), fur("#f7ebb8"), 5, 3)}
{at(236, 88, 6, "".join(plume(-4 + i * 4, -22 + i, 212 + i * 15, 62 - abs(i - 2) * 3, 12, YEL[i % 2]) for i in range(6)) + '<ellipse cx="44" cy="34" rx="14" ry="16" fill="#a8703c"/><ellipse cx="48" cy="28" rx="5" ry="6" fill="#c9945c"/>' + shaded("bl", "M14 16 C20 24 26 34 32 48 C22 46 10 34 4 22Z", *INKS) + shaded("bu", "M18 -12 C40 -16 58 0 56 28 C54 38 48 36 46 28 C40 18 30 14 16 14Z", *fur("#4a4950")) + shaded("head", "M-32 6 C-34 -22 -8 -34 14 -28 C30 -22 34 0 24 16 C10 30 -26 28 -32 6Z", *SNOW, '<circle cx="0" cy="8" r="11" fill="#f7e48c"/>') + look(11, -7, 6, "#2a1c18", "#c9c4bc"))}"""
save(__file__, ART)
