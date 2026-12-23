"""Hyaenodon in full chase: a huge narrow head, jaws wide open, body stretched out."""
from _mammal import *

BODY = [(96, 164, 25), (140, 158, 36), (196, 160, 40), (248, 146, 38), (290, 128, 31)]
JAW = "M-14 8 C8 16 36 30 66 46 C74 52 68 60 58 58 C30 54 -4 44 -24 24Z"
HEAD = "M-40 -10 C-36 -38 -4 -44 18 -32 C36 -26 56 -20 82 -14 C94 -10 96 4 88 10 C64 14 40 14 16 18 C-8 30 -44 20 -40 -10Z"
ART = f"""{ground()}
{tailed("tail", [(104, 156, 11), (64, 146, 8), (26, 168, 4)])}
{paw("hf", [(130, 172), (92, 202), (64, 216), (42, 234)], 20, STONE_FAR, claws=INK, rot=142)}{paw("af", [(284, 158), (324, 188), (366, 200), (398, 210)], 16, STONE_FAR, claws=INK, rot=10)}
{trunk("body", BODY, marks=rings(BODY, 6, 2, MARK, 8, 34, 1.1, .1))}
{paw("h", [(114, 170), (98, 218), (70, 238), (54, 258)], 29, STONE, claws=INK, rot=132)}{paw("a", [(262, 156), (298, 204), (340, 230), (368, 246)], 22, STONE, claws=INK, rot=20)}
{at(324, 104, 2, ear("e2", -4, -30, 8, 9, 17) + shaded("jaw", JAW, *STONE_FAR) + '<path d="M-10 8 L80 8 L62 48 C34 36 8 22 -10 8Z" fill="#4a4030"/>' + fangs([(30, 27, -9), (42, 33, -9), (59, 42, -16)]) + shaded("head", HEAD, *STONE) + fangs([(26, 14, 9), (38, 13, 10), (50, 12, 9), (72, 10, 18)]) + ear("e", -22, -26, -18, 11, 20) + eye(18, -16, 4.800) + nose(88, -7, 6.500))}"""
save(__file__, ART)
