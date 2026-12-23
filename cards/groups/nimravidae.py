"""Hoplophoneus, a false sabretooth, stretching up to rake its claws down a tree."""
from _mammal import *

BODY = [(110, 226, 28), (146, 206, 38), (188, 168, 38), (228, 132, 37), (252, 110, 30)]
TREE = shaded("tree", "M344 -10 H430 C424 80 424 180 428 240 C430 280 438 310 448 350 H322 C340 310 348 260 348 200 C350 120 348 50 344 -10Z", "#b3aa99", "#8c826c", "#665d4b", line("M392 20 v60 M414 60 v50 M398 220 v50 M376 270 v40", 3, "#665d4b"))
ART = f"""{ground()}{TREE}{line("M356 104 v66 M366 98 v76 M376 104 v64 M362 196 v26 M372 192 v36", 4, "#ddd5c4")}
{tailed("tail", [(98, 232, 11), (62, 248, 9), (30, 238, 8), (18, 212, 5)])}
{paw("hf", [(142, 224), (178, 252), (168, 286)], 21, STONE_FAR, claws=INK)}{paw("af", [(256, 122), (302, 122), (342, 104)], 17, STONE_FAR, claws=INK, rot=-72)}
{trunk("body", BODY, marks=dots(BODY, 6, 5, MARK, .55, 3) + dots(BODY, 6, 4.500, MARK, .05, 6), low=1.0)}
{paw("h", [(120, 222), (160, 250), (138, 289)], 32, STONE, claws=INK)}{paw("a", [(230, 136), (292, 156), (342, 142)], 25, STONE, claws=INK, rot=-76)}
{at(276, 80, -8, ear("e2", 4, -36, 12, 11, 19) + shaded("jaw", "M-10 14 C10 18 30 20 44 26 C52 34 50 46 42 46 C24 42 0 36 -16 26Z", *STONE_FAR) + shaded("head", "M-38 -14 C-34 -42 0 -48 22 -38 C38 -30 50 -20 58 -8 C62 4 56 14 44 18 C18 24 -14 32 -30 20 C-40 10 -42 -4 -38 -14Z", *STONE, f'<path d="M20 4 C34 -6 52 -4 66 4 V30 H12Z" fill="{CREAM}"/>') + '<path d="M36 12 L47 10 C50 26 46 40 38 50 C34 36 34 24 36 12Z" fill="#f6f3ea"/><path d="M47 10 C50 26 46 40 38 50 C43 36 44 24 43 11Z" fill="#d8cfba"/>' + ear("e", -16, -32, -16, 13, 21) + eye(22, -16, 5.400) + nose(56, -8, 7) + line("M56 6 C46 12 32 14 18 10", 2.400) + whiskers(44, 2, 26, DARK))}"""
save(__file__, ART)
