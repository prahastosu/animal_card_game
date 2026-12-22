"""Vaquita mother and calf: the smallest and rarest porpoise, with dark eye rings and lips."""
from _mammal import *

HIDE = fur("#8e979e")
INKY = "#33383d"
BODY = [(70, 168, 10), (108, 164, 25), (166, 156, 45), (230, 156, 52), (286, 164, 42), (314, 172, 31)]
FL = "M-8 -14 C14 -18 42 -4 56 18 C46 24 28 20 14 16 C2 16 -10 12 -8 -14Z"


def vaquita(k):
    return (at(74, 168, 0, shaded(k + "fl", "M8 -8 C-10 -14 -28 -32 -52 -34 C-52 -20 -42 -8 -32 2 C-42 12 -48 26 -46 38 C-26 30 -6 16 10 8Z", *HIDE)) + '<path d="M172 118 C176 88 194 70 214 62 C212 80 222 96 238 110Z" fill="#747d85"/>' + at(252, 196, 84, shaded(k + "f2", FL, *far(HIDE)), .85)
            + trunk(k, BODY, HIDE, "#e8ebeb", low=1.0, deep=.62) + f'<ellipse cx="306" cy="158" rx="14" ry="11" fill="{INKY}"/><path d="M346 176 C338 188 322 192 308 188 C312 182 320 184 330 180 C336 176 342 174 346 176Z" fill="{INKY}"/>' + look(307, 158, 4.200, "#1c1614", "#8e979e") + at(256, 194, 58, shaded(k + "f1", FL, *HIDE), 1.0))


ART = f"""{sea(34, "#a9d8dc", "#f1fbfb")}<path d="M0 306 C90 298 220 304 300 298 C360 294 410 300 448 298 V333 H0Z" fill="#d8c08c"/>{bubbles(392, 126, "#f1fbfb")}
{at(34, -10, 0, vaquita("m"), .98)}{at(96, 156, 0, vaquita("c"), .56)}{fish("p1", 396, 232, 180, .6, fur("#d9a441"))}{fish("p2", 366, 256, 184, .5, fur("#d9a441"))}"""
save(__file__, ART)
