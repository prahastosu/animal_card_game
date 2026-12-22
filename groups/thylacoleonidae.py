"""Thylacoleo: the marsupial lion, with bolt-cutter teeth and a huge hooked thumb claw."""
from _mammal import *

BODY = [(92, 190, 26), (132, 186, 40), (190, 188, 40), (246, 176, 42), (284, 154, 34), (300, 138, 27)]
HEAD = "M-36 -16 C-30 -44 0 -54 28 -44 C48 -38 62 -26 66 -12 C70 0 64 10 52 12 C36 14 18 24 -4 26 C-30 24 -42 6 -36 -16Z"
JAW = "M-16 14 C6 18 32 14 52 14 C62 20 60 32 48 34 C28 40 0 38 -16 30Z"


def thumb(x, y, rot):
    return at(x, y, rot, '<path d="M0 -6 C16 -10 28 -2 32 14 C22 8 10 6 0 6Z" fill="#2f2a1e"/>')


ART = f"""{ground()}
{tailed("tail", [(98, 184, 19), (58, 200, 14), (28, 232, 9), (14, 264, 4)])}
{paw("hf", [(140, 208), (166, 242), (156, 285)], 23, STONE_FAR, claws=INK)}{paw("af", [(272, 184), (308, 218), (318, 283)], 23, STONE_FAR, claws=INK)}
{trunk("body", BODY, marks=rings(BODY, 5, 2, MARK, 14, 38, 1.1, 0))}
{paw("h", [(110, 206), (140, 246), (118, 288)], 31, STONE, claws=INK)}{paw("a", [(248, 186), (280, 232), (262, 287)], 31, STONE, claws=INK)}{thumb(268, 276, 24)}
{at(318, 122, 4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + ear("e2", 14, -40, 16, 12, 19) + shaded("head", HEAD, *STONE, '<path d="M14 2 C30 -8 54 -8 70 0 V24 H14Z" fill="#d6cdb9"/>') + '<path d="M52 9 L62 6 Q62 18 55 27 Q51 18 52 9Z" fill="#f6f3ea"/><path d="M16 13 Q28 9 40 11 L36 21 L30 16 L23 23Z" fill="#f6f3ea"/>' + line("M12 15 C24 9 40 13 64 5", 2.6) + ear("e", -18, -36, -26, 14, 22) + eye(24, -20, 5.800) + nose(64, -14, 6.500) + spots([(42, -3, 1.600), (49, -7, 1.600), (51, 0, 1.600)], DARK), 1.1)}"""
save(__file__, ART)
