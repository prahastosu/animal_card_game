"""Greater bilby: rabbit-long ears, needle snout, silky blue-grey coat, black and white tail."""
from _mammal import *

FUR = fur("#93a0b0")
TAN = fur("#d3a27a")
BODY = [(118, 212, 28), (152, 198, 40), (202, 200, 36), (244, 196, 27), (268, 184, 21)]
HEAD = "M-22 -16 C-12 -32 10 -32 26 -20 C48 -8 80 4 94 14 C94 20 86 22 76 20 C52 20 24 24 0 22 C-24 18 -30 0 -22 -16Z"
TAIL = [(112, 200, 11), (76, 186, 9), (44, 196, 8), (18, 222, 4)]
ART = f"""{ground(**SAND)}
{tailed("tail", TAIL, fur("#2f2a2c"), '<path d="M0 180 H52 V240 H0Z" fill="#fdf7ee"/>')}{line("M52 186 q-14 -8 -24 0 M40 190 q-12 -2 -20 8", 3, "#fdf7ee")}
{paw("hf", [(160, 214), (188, 240), (160, 262), (176, 287)], 16, far(TAN), size=1.500)}{paw("af", [(252, 206), (272, 232), (288, 258)], 11, far(TAN), claws="#6b4a34")}
{trunk("body", BODY, FUR, "#fdf4e8", marks='<path d="M96 214 C120 196 160 200 176 226 L170 250 H90Z" fill="#d3a27a"/>')}
{paw("h", [(138, 212), (176, 244), (134, 266), (150, 289)], 24, TAN, size=1.500)}{paw("a", [(238, 208), (256, 238), (276, 268)], 14, TAN, claws="#6b4a34")}
{at(288, 172, 14, ear("e2", 0, -20, 6, 12, 78, fur("#b98f86"), "#e8aaa4", .35) + shaded("head", HEAD, *FUR, '<path d="M-26 8 C10 2 50 8 98 14 V30 H-26Z" fill="#fdf4e8"/>') + ear("e", -12, -16, -26, 15, 86, fur("#c49b8f"), "#f0b9b2", .35) + look(28, -6, 5.200, "#2a1c14", "#2a1c14") + nose(93, 14, 5, "#e08a94") + whiskers(74, 14, 24, "#8d8076"), 1.0)}"""
save(__file__, ART)
