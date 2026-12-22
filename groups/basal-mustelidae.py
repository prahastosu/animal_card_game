"""European badger digging: striped face, long front claws, earth flying out behind."""
from _mammal import *

FUR = fur("#8b8a86")
BLACK = ("#5a5452", "#2f2a2a", "#1c1819")
WHITE = "#f7f2e8"
BODY = [(80, 214, 32), (124, 192, 49), (184, 190, 52), (238, 204, 44), (276, 222, 34)]
clods = "".join(at(x, y, a, '<path d="M-7 -4 L3 -7 L8 1 L1 7 L-7 4Z" fill="#6f4f31"/>', s) for x, y, a, s in ((186, 262, 10, 1), (160, 270, 60, .8), (206, 252, 30, .7), (170, 246, 80, .7), (146, 256, 20, .6), (212, 274, 0, 1.1)))
ART = f"""{ground(**{**FOREST, "tufts": ((22, 30, -7), (36, 42, 4), (50, 26, 9))})}<path d="M252 296 C270 330 330 336 372 326 C400 318 410 304 414 295 C360 288 300 290 252 296Z" fill="#4a3320"/><path d="M160 298 C172 276 206 272 226 298Z" fill="#8a6440"/>
{tailed("tail", [(66, 206, 13), (40, 220, 12), (20, 238, 5)], fur("#c9c4ba"))}
{paw("hf", [(134, 220), (160, 254), (150, 288)], 20, far(BLACK), claws="#d9cbb0")}{paw("af", [(270, 232), (308, 262), (318, 300)], 19, far(BLACK), claws="#e9dcc4", size=1.100)}
{trunk("body", BODY, FUR, "#2f2a2a", low=1.0, deep=.5)}
{paw("h", [(98, 222), (128, 260), (110, 290)], 28, BLACK, claws="#d9cbb0")}{shaded("a", tube((240, 222, 28), (262, 262, 20), (288, 300, 14)), *BLACK)}{"".join(claw(284 + i * 6, 306 - i * 3, 66 - i * 14, 24, 3.600, "#e9dcc4") for i in range(4))}{clods}
{at(322, 236, 22, ear("e2", -4, -28, 6, 9, 13, far(BLACK), None) + shaded("head", "M-40 -8 C-34 -34 -8 -40 14 -30 C34 -22 56 -10 72 0 C78 8 72 18 60 18 C36 24 6 32 -18 28 C-38 22 -44 6 -40 -8Z", *fur(WHITE, .5, .16), '<path d="M-44 -14 C-26 -34 -6 -30 14 -20 C34 -10 50 -2 62 2 L56 10 C36 8 14 4 -6 6 C-22 8 -36 10 -44 6Z" fill="#2f2a2a"/>') + ear("e", -22, -18, -30, 10, 14, BLACK, WHITE) + look(20, -8, 4.200, "#120e0d", "#6b5a50") + nose(71, 2, 7, "#1c1716") + line("M66 14 C54 18 44 18 34 16", 2.400, "#6b625a") + whiskers(56, 8, 24, "#6b625a"), 1.06)}"""
save(__file__, ART)
