"""Plesiadapis: an early primate relative, squirrel-like, with claws and buck teeth."""
from _mammal import *

BODY = [(120, 194, 22), (156, 178, 34), (206, 172, 36), (252, 158, 28), (278, 142, 21)]
TAIL = [(118, 192, 12), (76, 188, 14), (40, 210, 16), (22, 250, 13), (34, 286, 5)]
HEAD = "M-26 -18 C-14 -36 10 -36 28 -24 C46 -14 70 -4 80 6 C82 16 72 20 58 20 C36 24 14 28 -6 24 C-28 20 -34 -2 -26 -18Z"
ART = f"""{shaded("log", "M0 262 C100 242 260 246 448 212 V262 C300 294 120 290 0 306Z", "#b3aa99", "#8c826c", "#665d4b", line("M60 272 q80 -14 150 -4 M260 262 q80 0 160 -24", 3, "#665d4b"))}{leaf(404, 222, -60, 1.1, "#a39982", "#766d59")}{leaf(424, 214, -20, 1, "#a39982", "#766d59")}
{tailed("tail", TAIL, STONE, rings(TAIL, 7, 3, MARK, 6))}
{paw("hf", [(162, 196), (194, 218), (180, 246)], 15, STONE_FAR, claws=INK)}{paw("af", [(268, 168), (304, 192), (326, 226)], 13, STONE_FAR, claws=INK)}
{trunk("body", BODY, marks=stripe(BODY, .6, 9, MARK))}
{paw("h", [(138, 196), (176, 222), (146, 252)], 23, STONE, claws=INK)}{paw("a", [(246, 176), (274, 208), (276, 243)], 18, STONE, claws=INK)}
{at(298, 128, 4, ear("e2", 4, -28, 10, 9, 15) + '<path d="M60 16 L74 12 L73 29 Q66 31 62 28Z" fill="#f6f3ea"/>' + shaded("head", HEAD, *STONE, '<path d="M8 10 C30 2 60 4 84 10 V32 H-6Z" fill="#d6cdb9"/>') + ear("e", -12, -24, -20, 11, 18) + eye(28, -9, 6.400) + nose(78, 5, 5.500) + whiskers(62, 10, 28, DARK), 1.08)}"""
save(__file__, ART)
