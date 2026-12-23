"""Red squirrel holding an acorn, tail curled up behind like a question mark."""
from _mammal import *

FUR = fur("#c4622d")
WHITE = "#fdf3e2"
BODY = [(196, 250, 40), (212, 212, 44), (240, 174, 33), (258, 148, 24)]
TAIL = [(178, 270, 14), (132, 262, 28), (98, 218, 34), (96, 162, 33), (122, 110, 32), (90, 78, 22), (60, 92, 10)]
HEAD = "M-28 -16 C-20 -38 8 -40 26 -28 C44 -18 58 -4 56 8 C54 18 42 24 28 24 C8 28 -14 28 -26 16 C-34 6 -34 -6 -28 -16Z"
ACORN = '<path d="M-10 -2 C-10 14 -4 20 0 24 C4 20 10 14 10 -2Z" fill="#d29a4e"/><path d="M-13 -2 C-12 -14 12 -14 13 -2 C8 2 -8 2 -13 -2Z" fill="#7a5230"/><path d="M0 -10 V-17" stroke="#7a5230" stroke-width="3"/>'
ART = f"""{ground(**FOREST)}{leaf(330, 306, -10, .8, "#c9803a", "#8f5522")}{at(372, 288, 100, ACORN, .9)}
{tailed("tail", TAIL, FUR, stripe(TAIL, -.1, 10, "#e39a5c"))}
{shaded("fa", tube((254, 184, 12), (286, 204, 8), (302, 194, 6)), *far(FUR))}
{trunk("body", BODY, FUR, WHITE, low=.7, deep=.62)}
{shaded("h", tube((198, 252, 36), (236, 262, 24), (222, 282, 13)), *FUR)}{shaded("hp", "M186 297 C182 284 196 278 218 279 C246 279 270 281 278 290 C280 297 274 299 264 299 H194Z", *FUR)}{line("M258 297 v-7 M268 297 v-6", 2, "#8a3f1a")}
{at(306, 186, 10, ACORN, 1.15)}{shaded("a", tube((236, 180, 16), (270, 210, 10), (298, 200, 7)), *FUR)}{hand(300, 198, -30, .6, fur("#8a3f1a"))}
{at(278, 122, 0, "".join(f'<path d="M{x} -30 L{x - 8} {-66 + d} L{x + 4} {-58 + d} L{x + 10} -28Z" fill="#a34e20"/>' for x, d in ((14, 4), (-14, 0))) + ear("e2", 14, -28, 10, 9, 26, far(FUR), "#e3a58a", .7) + shaded("head", HEAD, *FUR, f'<path d="M14 10 C30 -2 48 2 60 8 V32 H0Z" fill="{WHITE}"/>') + ear("e", -10, -26, -14, 11, 30, FUR, "#f0c0a6", .7) + look(20, -9, 7, "#1f130c", "#fdf3e2") + nose(54, 2, 5, "#5a3222") + line("M52 9 Q46 16 36 15", 2, "#8a3f1a") + whiskers(42, 6, 28, "#5a3222"), 1.08)}"""
save(__file__, ART)
