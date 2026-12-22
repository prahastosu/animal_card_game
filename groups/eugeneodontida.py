"""Helicoprion and its tooth whorl: a circular saw of old teeth coiled in the lower jaw."""
from _fish import *

P = [(56, 168, 8), (112, 162, 28), (184, 156, 48), (250, 152, 46), (304, 146, 32), (352, 142, 16), (378, 142, 8)]
turns = [(8 + i * 1.02, i * 24) for i in range(38)]
saw = "".join(at(round(r * cos(radians(a)), 1), round(r * sin(radians(a)), 1), a, f'<path d="M-3 {-2 - r * .1:.1f} L{4 + r * .24:.1f} 0 L-3 {2 + r * .1:.1f}Z" fill="{"#f6f3ea" if i % 2 else "#dcd3c0"}" stroke="#8c826c" stroke-width=".8"/>') for i, (r, a) in enumerate(turns))
SQUID = shaded("sq", "M34 0 C20 -14 -8 -14 -22 -8 L-22 8 C-8 14 20 14 34 0Z M34 0 L16 -20 L10 0 L16 20Z", "#d9d4ca", "#b7ad9b", "#8c826c") + line("M-22 -6 C-34 -12 -42 -4 -54 -10 M-22 -2 C-36 -4 -44 2 -58 0 M-22 3 C-36 6 -42 10 -54 8 M-22 7 C-32 14 -40 16 -48 18", 3.4, "#8c826c") + '<circle cx="-14" cy="-3" r="3.4" fill="#2f2a1e"/>'
ART = f"""{sea(26)}{caudal("t", 62, 168, 0, 54, 76, 68, .36, STONE_FAR, 0)}{blade("d", 196, 112, -4, 62, 58, 34, STONE_FAR)}
{fan("pf", 236, 188, 126, 66, 32, STONE_FAR, 0)}{shaded("jaw", "M262 168 C296 186 330 200 366 200 C376 206 372 218 360 222 C318 232 272 216 244 192Z", *STONE_FAR)}
<path d="M276 164 L384 150 L368 206 C336 202 304 188 276 172Z" fill="#4a4030"/>{at(334, 200, -30, f'<circle r="30" fill="{DARK}"/>' + saw, .92)}
{trunk("body", P, STONE, CREAM, gills(274, 158, 44, DARK, 5, 10), low=.92, deep=.45)}{fan("p", 216, 192, 128, 74, 36, STONE, 0)}
{eye(334, 136, 7)}{at(418, 226, 24, SQUID, .62)}{bubbles(404, 92)}"""
save(__file__, ART)
