"""Sulphur-crested cockatoo holding a nut in one foot, yellow crest fanned."""
from _feather import *

YEL = fur("#f7d02c")
SOOTY = "#6b6a70"
ART = f"""{bough(268, 262)}{leaf(60, 278, -130, 1)}{leaf(396, 272, -40, 1.1)}
{feathers(168, 246, 104, 128, 5, 72, 18, ("#f3eee4", "#ddd6ca"))}{shaded("body", tube((164, 244, 20), (178, 208, 41), (202, 162, 48), (222, 118, 34)), *SNOW)}
{shank("l", (186, 234), (196, 254), (190, 276), 18, SNOW, SOOTY, 1.35, True)}
{folded("w", 196, 146, -56, 136, 62, fur("#f3eee4"), fur("#f7ebb8"), 5, 3)}
{shaded("arm", tube((228, 196, 18), (258, 200, 11), (278, 182, 7)), *SNOW)}<ellipse cx="294" cy="158" rx="16" ry="19" fill="#a8703c"/><ellipse cx="289" cy="151" rx="6" ry="8" fill="#c9945c"/>{line("M278 184 C276 172 278 164 286 162 M280 184 C288 180 296 176 300 170 M278 184 C270 178 270 168 274 160", 6.5, SOOTY)}
{at(236, 88, 6, "".join(plume(-4 + i * 4, -22 + i, 212 + i * 15, 62 - abs(i - 2) * 3, 12, YEL[i % 2]) for i in range(6)) + shaded("bl", "M18 12 C28 14 36 18 40 26 C32 30 18 26 12 20Z", *INKS) + shaded("bu", "M18 -12 C40 -16 58 0 56 28 C54 38 48 36 46 28 C40 18 30 14 16 14Z", *fur("#4a4950")) + shaded("head", "M-32 6 C-34 -22 -8 -34 14 -28 C30 -22 34 0 24 16 C10 30 -26 28 -32 6Z", *SNOW, '<circle cx="0" cy="8" r="11" fill="#f7e48c"/>') + look(11, -7, 6, "#2a1c18", "#c9c4bc"))}"""
save(__file__, ART)
