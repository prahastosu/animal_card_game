"""Moropus reared up on its hind legs, hooking a branch down with huge claws: horse face, gorilla arms."""
from _mammal import *

BODY = [(120, 226, 36), (138, 190, 46), (170, 146, 46), (204, 106, 36)]
NECK = [(196, 116, 32), (224, 82, 22), (248, 56, 17)]
hooks = lambda x, y, a: "".join(claw(x + i * 2, y - 7 + i * 7, a + i * 10, 26, 4.500, INK) for i in range(3))
twig = "".join(leaf(x, y, a, s, "#a39982", "#766d59") for x, y, a, s in ((362, 96, 150, 1), (376, 104, 100, 1.1), (352, 78, 160, .9), (398, 92, 80, 1.1), (344, 62, 150, 1), (420, 80, 100, 1)))
ART = f"""{ground()}{shaded("tree", "M408 -10 H460 V350 H396 C410 260 414 120 408 -10Z", "#b3aa99", "#8c826c", "#665d4b", line("M430 40 v70 M436 170 v70", 3, "#665d4b"))}{line("M420 70 C392 100 366 94 340 58", 9, "#766d59")}{twig}
{tailed("tail", [(90, 226, 10), (62, 248, 8), (44, 276, 5)])}
{paw("hf", [(150, 228), (184, 256), (172, 285)], 25, STONE_FAR, claws=INK)}{shaded("af", tube((214, 122, 20), (276, 132, 14), (328, 100, 10)), *STONE_FAR)}{hooks(330, 98, -20)}
{trunk("body", BODY, low=.98)}{shaded("neck", tube(*NECK), *STONE)}
{paw("h", [(128, 222), (166, 256), (142, 289)], 36, STONE, claws=INK)}
{shaded("a", tube((188, 130, 30), (244, 176, 20), (316, 146, 13)), *STONE)}{hooks(320, 142, -26)}
{at(262, 48, 6, ear("e2", -14, -18, 10, 7, 18, tip=.6) + shaded("head", "M-28 -8 C-24 -26 -2 -28 14 -20 C32 -14 54 -10 70 -4 C80 2 78 18 66 20 C46 22 26 20 10 22 C-14 26 -34 14 -28 -8Z", *STONE, f'<path d="M50 -14 C46 2 48 12 54 30 H90 V-14Z" fill="#8c826c"/>') + ear("e", -20, -14, -18, 8, 21, tip=.6) + eye(12, -8, 4.200) + '<ellipse cx="69" cy="2" rx="4" ry="2.600" fill="#2f2a1e" transform="rotate(40 69 2)"/>' + line("M72 12 C62 14 54 13 46 10", 2.400))}"""
save(__file__, ART)
