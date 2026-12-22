"""Cheetah at full stretch: the fastest land animal, tail out as a rudder, black tear line on its face."""
from _mammal import *

FUR = fur("#e6b05c")
WHITE = "#fdf3e2"
INKY = "#2b2018"
BODY = [(108, 160, 24), (146, 146, 31), (196, 142, 33), (252, 150, 37), (298, 138, 26), (324, 122, 19)]
TAIL = [(112, 154, 9), (72, 134, 8), (34, 138, 8), (8, 158, 7)]
ART = f"""{ground(**SAVANNA)}<path d="M60 286 q-24 -14 -44 -2 q-14 10 6 14 h40Z M120 292 q-14 -10 -26 0Z" fill="#dcc48c"/>
{tailed("tail", TAIL, FUR, dots(TAIL, 3, 2.400, INKY, .1, 2, 18) + rings(TAIL, 5, 2, INKY, 18))}
{paw("hf", [(132, 164), (100, 204), (58, 212), (28, 236)], 17, far(FUR), claws=INKY, rot=70)}{paw("af", [(286, 160), (330, 186), (376, 176), (412, 184)], 13, far(FUR), claws=INKY, rot=-14)}
{trunk("body", BODY, FUR, WHITE, dots(BODY, 3, 3.600, INKY, .72, 1, 40) + dots(BODY, 3, 3.800, INKY, .32, 2, 40) + dots(BODY, 3, 3.400, INKY, -.08, 3, 40))}
{paw("h", [(122, 164), (118, 216), (74, 232), (48, 262)], 26, FUR, dots([(122, 164, 24), (118, 216, 15), (74, 232, 10), (48, 262, 7)], 3, 2.800, INKY, .3, 2) + dots([(122, 164, 24), (118, 216, 15), (74, 232, 10), (48, 262, 7)], 4, 2.600, INKY, -.3, 3), claws=INKY, rot=56)}
{paw("a", [(270, 158), (306, 208), (354, 214), (388, 222)], 19, FUR, dots([(270, 158, 19), (306, 208, 13), (354, 214, 10), (388, 222, 8)], 3, 2.600, INKY, .1, 4), claws=INKY, rot=-8)}
{at(348, 98, 6, ear("e2", 2, -28, 12, 10, 15, far(FUR), WHITE) + shaded("head", "M-30 -10 C-26 -34 -2 -40 18 -30 C32 -24 42 -14 46 -4 C48 8 42 18 30 20 C12 26 -14 26 -24 16 C-32 8 -34 0 -30 -10Z", *FUR, f'<path d="M14 6 C26 -4 40 -4 54 2 V30 H4Z" fill="{WHITE}"/>' + spots([(-16, -18, 2), (-8, -28, 2), (0, -20, 2), (-20, -4, 2), (-10, -8, 2), (6, -30, 2)], INKY)) + ear("e", -14, -24, -16, 11, 16, FUR, WHITE) + line("M22 -8 C27 -3 29 2 28 7", 3.400, INKY) + look(18, -13, 5, "#d98a24", INKY) + nose(45, -5, 5.500, INKY) + line("M42 6 C36 11 28 12 20 10", 2.200, INKY) + whiskers(32, 2, 22, "#8a6a3c"), 1.06)}"""
save(__file__, ART)
