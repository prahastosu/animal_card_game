"""Thylacosmilus: a pouched mammal with sabre teeth that grew all its life and flanges on the chin to guard them."""
from _mammal import *

BODY = [(98, 176, 24), (138, 174, 36), (194, 180, 35), (250, 172, 38), (286, 156, 32), (304, 142, 26)]
HEAD = "M-28 -16 C-22 -40 2 -48 24 -40 C44 -36 66 -26 74 -12 C78 0 72 10 60 12 C44 14 26 22 6 24 C-20 22 -34 4 -28 -16Z"
JAW = "M-10 14 C10 18 30 14 48 14 C58 26 64 48 56 60 C46 60 38 46 30 36 C16 36 0 34 -10 28Z"
ART = f"""{ground()}
{tailed("tail", [(100, 170, 14), (66, 178, 10), (36, 206, 7), (20, 236, 4)])}
{paw("hf", [(130, 190), (160, 222), (144, 254), (154, 286)], 24, STONE_FAR, claws=INK)}{paw("af", [(272, 184), (302, 222), (306, 284)], 22, STONE_FAR, claws=INK)}
{trunk("body", BODY, marks=rings(BODY, 6, 2, MARK, 8, 44, 1.1, .1))}
{paw("h", [(112, 190), (140, 228), (114, 260), (122, 290)], 30, STONE, claws=INK)}{paw("a", [(250, 184), (272, 230), (260, 289)], 28, STONE, claws=INK)}
{at(318, 130, 4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + ear("e2", 8, -34, 14, 9, 17) + shaded("head", HEAD, *STONE, '<path d="M16 2 C32 -8 62 -6 76 0 V24 H16Z" fill="#d6cdb9"/>') + '<path d="M44 4 C46 26 46 48 40 66 C54 54 62 30 60 4Z" fill="#f6f3ea" stroke="#b9ae97" stroke-width="1.500"/>' + '<path d="M38 2 Q52 -6 66 4 Q54 14 38 10Z" fill="#c2b9a4"/>' + ear("e", -12, -28, -24, 11, 20) + eye(24, -18, 5.600) + nose(72, -14, 6) + spots([(48, -4, 1.500), (55, -7, 1.500), (56, 0, 1.500)], DARK), 1.1)}"""
save(__file__, ART)
