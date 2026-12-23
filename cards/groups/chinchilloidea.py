"""Chinchilla on a mountain rock: the densest fur of any land animal, big round ears, squirrel-like tail."""
from _mammal import *

FUR = fur("#a3acba")
WHITE = "#f6f4f2"
BODY = [(152, 196, 52), (188, 174, 60), (236, 160, 46), (262, 146, 34)]
TAIL = [(118, 224, 14), (76, 216, 21), (50, 174, 22), (62, 128, 18), (92, 106, 11)]
ART = f"""{shaded("rock", "M40 350 C46 292 90 262 170 254 C250 246 340 246 384 274 C410 294 420 320 424 350Z", "#d6cfd2", "#b3abb1", "#898089", line("M130 284 l34 20 l-6 40 M310 270 l20 30 l-8 40 M220 296 h44", 3, "#958c95"))}
{tailed("tail", TAIL, FUR, stripe(TAIL, .5, 9, "#6d7584"))}
{paw("af", [(270, 190), (292, 222), (300, 246)], 13, far(FUR))}
{trunk("body", BODY, FUR, WHITE, low=1.02)}
{shaded("h", tube((166, 208, 38), (206, 226, 24), (194, 244, 14)), *FUR)}{shaded("hp", "M168 258 C166 244 180 240 204 242 C234 242 254 246 260 252 C260 259 254 260 246 260Z", *fur("#cfd2d8"))}
{paw("a", [(248, 188), (268, 222), (262, 250)], 17, FUR, end=fur("#cfd2d8"))}
{at(286, 126, 0, ear("e2", 12, -34, 20, 23, 50, far(FUR), "#d8a6a4") + shaded("head", "M-38 -16 C-30 -44 4 -50 28 -38 C50 -28 66 -8 64 6 C62 20 48 26 34 26 C12 32 -16 32 -30 20 C-42 10 -44 -4 -38 -16Z", *FUR, f'<path d="M14 10 C30 -4 52 -2 68 6 V36 H0Z" fill="{WHITE}"/>') + ear("e", -16, -32, -20, 26, 58, FUR, "#e6b8b4") + look(24, -13, 8, "#17100c", "#5c6472") + nose(61, 1, 5.500, "#d98f96") + line("M58 9 Q50 17 40 15", 2, "#7a8290") + line("M48 6 l44 -6 M47 10 l46 6 M46 14 l40 18 M48 3 l38 -16", 1.400, "#5c6472"), 1.08)}"""
save(__file__, ART)
