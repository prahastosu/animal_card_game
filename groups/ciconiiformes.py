"""Marabou stork standing like an undertaker: bald pink head, throat pouch, cloak of dark wings."""
from _feather import *

SLATE = fur("#4a5560")
SKIN = fur("#d98f80")
ART = f"""{ground(**SAVANNA)}
{shank("lf", (218, 204), (240, 238), (232, 288), 15, far(SNOW), "#8f949a", 1.150)}
{feathers(136, 214, 112, 146, 6, 58, 17, ("#2f363e", "#3d4650"))}
{shaded("body", tube((140, 212, 22), (172, 184, 45), (212, 140, 50), (240, 110, 36)), *SNOW)}
{shank("l", (190, 212), (212, 246), (200, 291), 17, SNOW, "#a9adb2", 1.150)}
{folded("w", 222, 128, -46, 160, 84, SLATE, fur("#2f363e"), 5, 3, line("M-30 26 C-60 34 -90 26 -118 6", 5, "#dfe3e6"))}
{shaded("ruff", fuzz([(206, 104, 20), (236, 108, 26), (262, 116, 18)], 7) + " M244 116 a18 18 0 1 1 36 0 a18 18 0 1 1 -36 0Z", *SNOW)}
{shaded("neck", tube((244, 112, 16), (270, 92, 13), (278, 70, 13)), *SKIN)}{shaded("pouch", tube((276, 96, 11), (286, 128, 13), (288, 162, 12)), *fur("#e0786c"), spots([(284, 120, 2), (290, 136, 2), (284, 150, 2)], "#a84a40"))}
{at(290, 56, 26, shaded("bl", "M10 6 C50 14 96 18 134 16 C100 26 50 26 6 20Z", *fur("#b3a68c")) + shaded("bu", "M8 -16 C50 -14 100 0 138 14 C100 16 50 14 6 10Z", *fur("#cfc2a6")) + shaded("head", "M-24 4 C-26 -18 -4 -26 12 -20 C24 -14 26 2 18 14 C4 22 -20 22 -24 4Z", *SKIN, spots([(-12, -8, 2.500), (-4, -16, 2), (-14, 4, 2.500), (4, 12, 2)], "#8a4a40")) + look(5, -6, 4.600, "#3a2414", "#8a4a40") + line("M-16 -18 l-5 -8 M-8 -22 l-2 -9 M0 -24 l2 -8", 2, "#6b5a50"))}"""
save(__file__, ART)
