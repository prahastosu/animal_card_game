"""Seahorse father holding on to the eelgrass by his tail, brood pouch full."""
from _fish import *

GOLD = fur("#f0a83c")
P = [(262, 266, 5), (242, 284, 6), (222, 268, 7), (228, 240, 10), (246, 210, 18), (240, 168, 32), (216, 128, 29), (212, 94, 21), (232, 66, 22)]
s_ = smooth(P)
ridges = line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} Q{x + ny * -5:.0f} {y + nx * 5:.0f} {x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in s_[14:66:4]), 2.8, "#b8742c")
knobs = "".join(f'<circle cx="{x + nx * r:.1f}" cy="{y + ny * r:.1f}" r="5" fill="#d98c2c"/>' for x, y, r, nx, ny in s_[18:78:5])
baby = lambda x, y, s: at(x, y, 0, line("M0 0 C-8 -10 6 -18 0 -28 C-4 -36 4 -42 10 -38 L20 -34", 6, "#e8b85c") + line("M0 0 C6 6 -2 12 -6 6", 3.4, "#e8b85c") + '<circle cx="8" cy="-37" r="1.8" fill="#3a2410"/>', s)
ART = f"""{ripples((40, 60), (330, 250))}{bed()}{line("M254 304 C262 240 250 180 268 110 M286 304 C300 230 290 180 318 130", 9, "#6fa35c")}{line("M120 304 C110 250 126 210 112 160 M90 304 C76 260 90 230 74 200 M392 304 C400 260 388 230 404 190", 9, "#8fb85c")}
{fan("d", 208, 176, 172, 46, 52, fur("#f7d08c"), 5)}{knobs}{shaded("body", tube(*P), *GOLD, ridges)}{shaded("pouch", tube((262, 218, 9), (266, 192, 17), (262, 164, 10)), *fur("#f7c878"))}
{line("M262 272 C276 262 270 250 256 254", 8, "#d98c2c")}
{shaded("head", "M206 70 C204 44 226 32 246 38 C262 44 268 54 276 62 L318 76 C326 74 330 80 328 88 C326 94 320 96 314 92 L270 88 C256 98 236 100 222 94 C212 88 208 80 206 70Z", *GOLD, line("M280 70 l-3 14 M292 74 l-3 13", 2.4, "#b8742c"))}{line("M226 40 l-6 -16 M234 37 l0 -18 M242 38 l8 -15", 6, "#d98c2c")}{fan("p", 218, 92, 160, 24, 24, fur("#f7d08c"), 3)}{look(246, 62, 8, "#f7f0d9", "#7a4a18")}
{baby(362, 120, 1)}{baby(384, 170, .85)}{baby(340, 180, .8)}{baby(146, 110, .85)}"""
save(__file__, ART)
