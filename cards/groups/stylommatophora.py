"""Garden snail setting off after rain, eyes up on stalks, leaving a silver road behind."""
from _soft import *

SKIN = fur("#c9a87c")
P = [(40, 268, 5), (100, 262, 17), (190, 256, 24), (270, 250, 25), (322, 222, 24), (352, 184, 22)]
shell, _ = coil("shell", 186, 158, 112, 2.1, 3.6, 100, fur("#c97f3c"), turn=-1)
band = lambda f, w, c: line("M" + " L".join(f"{186 + r * cos(radians(a)):.0f} {158 + r * sin(radians(a)):.0f}" for i in range(0, 64) for a, r in ((100 + i * 13, 112 / (1 + 1.1 / 3.1) * 2.1 ** (-i * 13 / 360) * (1 + f)),)), w, c)
ART = f"""<path d="M-10 -10 H458 V343 H-10Z" fill="#d9ecf3"/><path d="M-10 262 C100 232 320 290 458 244 V343 H-10Z" fill="#6faa4c"/><path d="M-10 262 C100 232 320 290 458 244 V258 C320 304 100 248 -10 278Z" fill="#9ccc78"/>{line("M30 343 L90 268 M160 343 L210 272 M300 343 L330 278 M410 343 L426 266", 5, "#4f8a34")}
{line("M-10 276 C20 270 40 272 60 276", 7, "#e6f3f7")}{"".join(line(f"M{x} {y} l-5 16", 4, "#a8d0e4") for x, y in ((50, 50), (330, 40), (400, 90), (30, 150), (90, 100), (420, 180), (290, 80)))}
{shaded("body", tube(*P), *SKIN, line("M60 280 C160 270 260 276 330 240", 4, "#96744a") + spots([(300, 232, 3), (320, 216, 3), (334, 200, 3), (290, 250, 3), (312, 246, 3), (120, 262, 3), (90, 264, 3)], "#96744a"))}{line("M358 176 C366 150 372 130 376 104 M344 170 C344 144 338 124 332 106", 9, "#c9a87c")}<circle cx="377" cy="100" r="8" fill="#5f4428"/><circle cx="331" cy="102" r="8" fill="#5f4428"/><circle cx="379" cy="98" r="2.400" fill="#fff"/><circle cx="333" cy="100" r="2.400" fill="#fff"/>{line("M368 194 l14 10 M362 202 l8 14", 7, "#c9a87c")}{line("M366 188 q-8 10 -18 8", 3, "#7a5a34")}
<circle cx="186" cy="158" r="13" fill="#9a5420"/>{shell}{band(.05, 7, "#7a4218")}{shine("M110 134 C116 112 130 94 150 84", 8, .4)}{at(400, 280, 0, '<ellipse rx="15" ry="11" fill="#d9f0f7" fill-opacity=".85"/><circle cx="-4" cy="-4" r="3" fill="#fff"/>')}"""
save(__file__, ART)
