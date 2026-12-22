"""Slow loris creeping along a branch: giant eyes ringed in brown, tiny ears, a grip that never lets go."""
from _mammal import *

FUR = fur("#c9a27a")
CREAMY = "#fbeedb"
BODY = [(108, 180, 30), (150, 166, 44), (204, 164, 45), (250, 158, 36)]
grip = lambda x, y: "".join(f'<path d="{tube((x + i * 9, y - 6, 5), (x + 3 + i * 9, y + 8, 5), (x + 1 + i * 9, y + 20, 4))}" fill="{("#e6b9a0", "#d9a58c")[i % 2]}"/>' for i in range(4))
BR = "M0 246 C110 232 220 246 320 226 C380 214 420 204 448 196 V222 C400 236 350 250 300 258 C200 272 100 262 0 276Z"
ART = f"""{paw("hf", [(160, 190), (190, 214), (184, 236)], 15, far(FUR))}{shaded("af", tube((262, 176, 14), (318, 184, 11), (352, 214, 8)), *far(FUR))}
{shaded("br", BR, "#a5814f", "#86643c", "#5f4526", line("M40 254 q80 -8 150 0 M260 250 q70 -8 150 -34", 3, "#6f4f31"))}{leaf(412, 202, -70, 1.1)}{leaf(430, 198, 40, .9)}{leaf(30, 246, -120, 1)}
{trunk("body", BODY, FUR, CREAMY, stripe(BODY, .62, 11, "#8a5a38"))}
{shaded("h", tube((128, 186, 28), (166, 212, 18), (134, 236, 12)), *FUR)}{grip(120, 240)}
{shaded("a", tube((236, 180, 21), (268, 208, 14), (268, 230, 10)), *FUR)}{grip(254, 235)}{grip(342, 212)}
{at(302, 126, 0, ear("e1", -36, -26, -46, 12, 18, FUR, "#8a5a38") + ear("e2", 36, -26, 46, 12, 18, FUR, "#8a5a38") + shaded("head", "M0 -50 C30 -50 50 -30 50 -2 C50 28 28 44 0 44 C-28 44 -50 28 -50 -2 C-50 -30 -30 -50 0 -50Z", *FUR, f'<path d="M-7 -52 H7 L10 12 L26 30 L0 50 L-26 30 L-10 12Z" fill="{CREAMY}"/><ellipse cx="-24" cy="-2" rx="20" ry="22" fill="#7a4a2c" transform="rotate(16 -24 -2)"/><ellipse cx="24" cy="-2" rx="20" ry="22" fill="#7a4a2c" transform="rotate(-16 24 -2)"/>') + look(-23, 0, 13, "#a8642a", "#3a2212") + look(23, 0, 13, "#a8642a", "#3a2212") + nose(0, 18, 5.500, "#5a3a30") + line("M-9 28 Q0 34 9 28", 2.200, "#8a5a45"), 1.1)}"""
save(__file__, ART)
