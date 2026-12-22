"""Tasmanian devil snarling: black coat, white chest bar, ears glowing pink, jaws that crack bone."""
from _mammal import *

FUR = ("#5b5254", "#39322f", "#1e1917")
BODY = [(96, 212, 26), (136, 204, 38), (190, 202, 39), (242, 194, 38), (278, 180, 32)]
SKULL = "M-34 -18 C-26 -42 4 -48 28 -38 C48 -32 68 -24 74 -12 C78 -2 72 6 62 6 C40 6 20 12 -2 16 C-28 18 -42 2 -34 -18Z"
JAW = "M-18 10 C4 16 34 28 56 40 C58 50 46 56 34 52 C10 48 -12 40 -22 26Z"
ART = f"""{ground(**MEADOW)}
{tailed("tail", [(100, 206, 16), (64, 212, 13), (32, 232, 8), (12, 256, 3)], FUR)}
{paw("hf", [(142, 220), (166, 248), (158, 285)], 18, far(FUR), claws="#cfc3b0")}{paw("af", [(262, 208), (288, 240), (292, 284)], 18, far(FUR), claws="#cfc3b0")}
{trunk("body", BODY, FUR, None, '<path d="M86 190 C96 186 108 192 114 204 C104 206 92 202 86 190Z" fill="#fdf7ee"/><path d="M250 224 C270 226 292 212 306 184 L318 196 C304 226 276 242 250 238Z" fill="#fdf7ee"/>')}
{paw("h", [(114, 220), (142, 254), (124, 288)], 24, FUR, claws="#cfc3b0")}{paw("a", [(236, 206), (264, 244), (250, 288)], 23, FUR, claws="#cfc3b0")}
{at(300, 162, -2, '<path d="M-10 6 L62 4 Q44 20 48 40 L-6 30Z" fill="#a83a4c"/><path d="M4 22 C18 18 36 28 44 40 L16 38Z" fill="#ee8f9b"/>' + shaded("jaw", JAW, *FUR) + fangs([(50, 38, -13), (40, 33, -8), (30, 28, -8), (20, 23, -7)], "#fffaf0", 3.400) + ear("e2", 14, -36, 14, 11, 21, FUR, "#e8707c") + shaded("head", SKULL, *FUR) + fangs([(62, 4, 15), (52, 5, 9), (42, 6, 9), (32, 8, 8), (22, 10, 7)], "#fffaf0", 3.600) + ear("e", -14, -32, -22, 14, 25, FUR, "#e8707c") + look(32, -20, 5, "#7a4a22", "#120d0b") + line("M22 -32 L42 -25", 4, "#1e1917") + nose(72, -14, 7, "#120d0b") + whiskers(56, -4, 26, "#cfc3b0"), 1.08)}"""
save(__file__, ART)
