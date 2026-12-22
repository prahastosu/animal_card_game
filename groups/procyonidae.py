"""Raccoon sitting at the water's edge, feeling a crayfish with its clever hands: mask and ringed tail."""
from _mammal import *

FUR = fur("#8d8780")
INKY = "#2b2625"
PALE = "#ece6da"
TAIL = [(126, 262, 14), (86, 268, 21), (46, 246, 22), (30, 204, 18), (42, 170, 8)]
CRAY = '<path d="M-4 -5 C10 -9 24 -6 30 0 C24 6 10 9 -4 5Z" fill="#c8452c"/><path d="M-4 -5 L-18 -9 L-15 0 L-18 9 L-4 5Z" fill="#a33420"/><path d="M28 -3 q10 -10 18 -8 M28 3 q10 10 18 8 M6 6 l-3 7 M13 7 l0 7" fill="none" stroke="#c8452c" stroke-width="3" stroke-linecap="round"/>'
ART = f"""{ground(**{**FOREST, "tufts": ((22, 30, -7), (14, 42, 4), (90, 20, 5))})}<path d="M290 298 C330 288 400 288 448 292 V333 H300 C284 320 280 306 290 298Z" fill="#7fb8c4"/>{line("M330 306 h50 M360 318 h54", 3, "#b9dde3")}
{tailed("tail", TAIL, FUR, rings(TAIL, 8, 4, INKY, 5))}
{shaded("l2", tube((206, 252, 28), (256, 262, 18), (250, 284, 11)), *far(FUR))}{at(262, 296, 0, shaded("p2", "M-20 0 C-20 -14 4 -16 22 -13 C36 -10 40 -3 36 0Z", *fur("#3f3836")))}
{shaded("a2", tube((230, 180, 16), (274, 208, 11), (302, 200, 8)), *far(FUR))}{hand(302, 200, -14, .85, fur("#3f3836"))}
{shaded("body", tube((170, 246, 46), (178, 212, 50), (200, 170, 42), (216, 140, 32)), *FUR, f'<path d="M236 140 C254 190 244 240 210 290 H280 V140Z" fill="{PALE}"/>')}
{shaded("l1", tube((168, 254, 38), (222, 262, 25), (210, 284, 14)), *FUR)}{at(218, 298, 0, shaded("p1", "M-24 0 C-24 -16 4 -18 26 -15 C42 -12 46 -3 42 0Z", *fur("#3f3836"), line("M28 -1 v-7 M35 -1 v-6", 2, "#14100f")))}
{at(322, 190, -12, CRAY, 1.1)}{shaded("a1", tube((204, 176, 23), (246, 220, 14), (300, 214, 9)), *FUR)}{hand(302, 212, -24, .95, fur("#3f3836"))}
{at(238, 106, 4, ear("e2", 10, -36, 18, 13, 24, far(FUR), PALE, .3) + shaded("head", "M-40 -8 C-36 -38 -4 -48 22 -36 C42 -28 58 -10 70 2 C74 12 66 20 52 20 C28 30 -8 34 -28 22 C-42 12 -44 2 -40 -8Z", *FUR, f'<path d="M-6 -26 C14 -34 34 -28 46 -14 L40 -4 C26 -18 8 -18 -8 -10Z" fill="{PALE}"/><path d="M-20 -4 C-4 -18 24 -20 40 -4 C46 4 40 12 28 12 C8 14 -8 22 -30 18Z" fill="{INKY}"/><path d="M30 8 C46 -4 66 -4 80 8 V34 H-10 C10 26 22 18 30 8Z" fill="{PALE}"/>') + ear("e", -18, -32, -18, 14, 26, FUR, PALE, .3) + look(22, -6, 5.500, "#5a3418", "#fffaf0") + nose(69, 1, 6.500, "#17110f") + line("M64 13 C54 18 46 18 38 15", 2.300, "#6b625a") + whiskers(54, 8, 26, "#fffaf0"), 1.08)}"""
save(__file__, ART)
