"""Spotted ratfish flapping its wing-like fins over the seabed: glowing green eyes, rat's tail."""
from _fish import *

BRONZE = fur("#a8744c")
P = [(8, 230, 1.5), (60, 214, 4), (120, 190, 12), (186, 172, 28), (244, 156, 42), (298, 150, 40), (334, 158, 24)]
WHITE = "#fdf6e8"
ART = f"""{deep("#2f5a78", "#7fa8c4")}{bed("#b8b08c", "#8a8464")}
{edge("d2", P, 12, 38, lambda t: 9 + 9 * t, far(BRONZE), rays=4)}{edge("v", P, 8, 26, 8, far(BRONZE), side=-1, rays=0)}{blade("d1", 252, 118, 4, 34, 62, 34, far(BRONZE))}{line("M268 116 C258 96 242 72 220 56", 5, WHITE)}
{fan("pf", 268, 176, 34, 74, 62, far(BRONZE))}{trunk("body", P, BRONZE, "#e6d3b4", dots(P, 3, 4, WHITE, .55, 24, 60) + dots(P, 4, 3.4, WHITE, .1, 22, 56), low=1, deep=.5)}
{fan("pv", 190, 196, 122, 34, 30, BRONZE, 3)}{fan("p", 244, 180, 128, 92, 74, fur("#8a5c3a"), 5)}
{line("M352 172 C344 182 332 186 320 182 M326 184 l-3 10", 3, "#5a3a24")}{line("M288 126 C280 142 280 160 286 176 M338 140 C330 146 324 154 322 164", 2.6, "#6b4630")}
{look(312, 140, 13, "#5fe0a0", "#3a2418")}"""
save(__file__, ART)
