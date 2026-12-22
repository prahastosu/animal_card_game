"""Petrolacosaurus: one of the first two-holed skulls; a slim, long-legged lizard shape chasing an insect."""
from _reptile import *

BODY = [(6, 206, 2), (40, 228, 5), (82, 240, 8), (124, 232, 13), (168, 218, 21), (218, 206, 22), (256, 184, 17), (276, 154, 13), (290, 132, 12)]
HEAD = "M-16 -11 C-4 -23 16 -24 34 -15 C52 -9 68 -1 70 6 C68 13 58 13 46 13 C28 15 10 18 -4 16 C-18 12 -22 -2 -16 -11Z"
BUG = '<ellipse rx="13" ry="4" fill="#5f5747"/><circle cx="14" r="4.500" fill="#5f5747"/><path d="M4 -2 C0 -20 -10 -28 -22 -28 C-18 -16 -8 -6 4 -2Z M4 2 C2 16 -6 24 -18 26 C-16 14 -8 6 4 2Z" fill="#cfc8ba" stroke="#8c826c" stroke-width="1.500"/><path d="M8 -2 C10 -20 4 -30 -4 -34 C-6 -20 0 -8 8 -2Z" fill="#dedad2" stroke="#8c826c" stroke-width="1.500"/>'
ART = f"""{ground()}{at(406, 92, -18, BUG, 1.1)}
{limb("hf", [(168, 226), (206, 238), (184, 264), (196, 287)], 13, STONE_FAR, 5, 12, 13, 18)}{limb("af", [(246, 200), (284, 218), (290, 285)], 12, STONE_FAR, 5, 12, 13, 18)}
{trunk("body", BODY, marks=rings(BODY, 6, 2, MARK, 6, 58, 1.1, .1))}
{limb("h", [(146, 226), (188, 246), (150, 268), (164, 292)], 17, STONE, 5, 12, 15, 18)}{limb("a", [(230, 206), (266, 232), (250, 292)], 15, STONE, 5, 12, 15, 18)}
{at(292, 122, -10, shaded("head", HEAD, *STONE) + line("M68 8 C52 7 34 9 16 11", 2.2) + eye(23, -5, 5.4) + '<ellipse cx="62" cy="1" rx="2" ry="1.400" fill="#2f2a1e"/>', 1.12)}"""
save(__file__, ART)
