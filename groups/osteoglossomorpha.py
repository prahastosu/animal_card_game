"""Silver arowana, the water monkey, leaping to snatch a beetle off a leaf."""
from _feather import swell
from _fish import *

SILVER = fur("#b9c0b4", .4, .3)
P = [(124, 270, 8), (128, 226, 21), (148, 176, 30), (186, 128, 31), (226, 96, 24), (248, 84, 13)]
sc = "".join(line(f"M{x + nx * r * o:.0f} {y + ny * r * o:.0f} q{-ny * 5 + nx * 6:.0f} {nx * 5 + ny * 6:.0f} {nx * 13:.0f} {ny * 13:.0f}", 2.2, "#7f8a80") for x, y, r, nx, ny in smooth(P)[8:38:3] for o in (-.7, -.2, .3))
ART = f"""{line("M448 20 C410 30 380 40 340 44", 7, "#7a5a3c")}{leaf(352, 44, 150, 1.3)}{leaf(396, 34, 100, 1.1)}{leaf(420, 28, 60, 1)}
{at(296, 62, -10, '<ellipse rx="15" ry="11" fill="#2f7a5c"/><path d="M0 -11 V11 M-15 0 H15" stroke="#1c4a38" stroke-width="2"/><circle cx="-15" cy="0" r="6" fill="#1c4a38"/>' + line("M-8 8 l-6 9 M0 10 l0 10 M8 8 l6 9 M-19 -3 l-8 -5", 2.6, "#1c4a38"))}
{edge("d", P, 3, 20, 22, fur("#8a9a8c"), rays=3)}{edge("a", P, 2, 28, 24, fur("#8a9a8c"), side=-1, rays=3)}{fan("pf", 214, 126, 74, 58, 26, far(SILVER), 3)}
{trunk("body", P, SILVER, "#f3f1e6", sc, low=.96, deep=.4)}{shaded("jaw", "M214 118 C234 116 256 104 268 74 C274 70 280 74 278 82 C272 108 246 130 222 130Z", *far(SILVER))}{line("M270 72 L282 50 M274 76 L292 60", 4, "#8a948a")}<path d="M236 100 L252 74 L270 76 C264 94 250 106 236 100Z" fill="#c9807a"/>
{fan("p", 196, 140, 96, 66, 28, SILVER, 4)}{line("M202 96 C198 112 204 126 214 134", 3, "#6b766c")}{look(230, 86, 6.5, "#e8c04c", "#3f4a40")}
{swell(270, "#7fb8a8")}<path d="M66 282 C70 244 84 250 92 262 C98 226 112 232 114 252 C130 228 142 236 146 258 C160 240 172 252 184 284Z" fill="#e6f5f0"/><g fill="#e6f5f0"><circle cx="76" cy="222" r="4"/><circle cx="96" cy="200" r="3"/><circle cx="176" cy="232" r="4"/><circle cx="190" cy="250" r="3"/></g>{swell(286, "#5f9a8c", 1)}{line("M240 306 h70 M50 312 h60 M350 300 h60", 3, "#b9dccf")}"""
save(__file__, ART)
