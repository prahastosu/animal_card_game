"""Xiphactinus, the bulldog fish: upturned jaw, fangs, and a fish nearly its own size in trouble."""
from _fish import *

P = [(76, 164, 10), (130, 162, 27), (204, 162, 40), (272, 166, 42), (316, 172, 32)]
ART = f"""{sea(24)}{bubbles(300, 74)}<g transform="translate(24 14) scale(.92)">{caudal("t", 80, 164, 0, 70, 88, 88, .3, STONE_FAR, 5)}{fan("d", 156, 134, 224, 40, 30, STONE_FAR, 4)}{edge("a", P, 8, 20, lambda t: 6 + 26 * t, STONE_FAR, side=-1, rays=3)}
{shaded("jaw", "M284 196 C310 212 346 210 366 192 L386 138 C396 142 398 154 394 168 C384 210 348 234 312 226 C294 220 284 208 284 196Z", "#968b75", "#857b67", "#665d4b")}<path d="M316 152 L386 140 L366 200 C346 212 322 206 308 194Z" fill="#4a4030"/>{fangs([(372, 190, -22), (358, 200, -18), (344, 204, -14), (380, 170, -18)], w=3.6)}
{trunk("body", P, STONE, CREAM, "".join(line(f"M{x} {y} q8 7 0 14", 2.2, MARK) for k, y in enumerate((140, 154, 168)) for x in range(112 + k % 2 * 10, 262, 20)), low=.98, deep=.45)}
{shaded("head", "M276 128 C304 122 344 128 368 144 C374 150 372 158 364 160 C344 160 330 168 322 184 C312 208 292 214 276 206 C266 182 266 150 276 128Z", *STONE, line("M296 134 C288 158 290 182 300 200", 3))}{fangs([(362, 160, 20), (350, 161, 15), (338, 166, 13)], w=3.6)}{eye(322, 146, 8)}
{fan("p", 262, 200, 118, 70, 24, STONE, 4)}{fan("v", 176, 198, 128, 32, 22, STONE, 3)}</g>
{at(396, 236, 200, shaded("prey", "M44 0 C24 -20 -20 -20 -40 0 L-60 -16 C-54 -6 -54 6 -60 16 L-40 0 C-20 20 24 20 44 0Z", "#d9d4ca", "#b7ad9b", "#8c826c") + '<circle cx="28" cy="3" r="3.4" fill="#2f2a1e"/>', .72)}"""
save(__file__, ART)
