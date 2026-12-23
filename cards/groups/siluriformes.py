"""Wels catfish on the river bottom: a mouth like a mailbag and whiskers that taste."""
from _fish import *

MUD = fur("#5f6a5a")
P = [(36, 214, 6), (92, 216, 17), (162, 210, 31), (236, 204, 45), (304, 206, 50), (348, 214, 40)]
blot = "".join(dots(P, 5, 6, "#3f493c", o, a, 44, 1.6) for o, a in ((.7, 8), (.25, 11), (-.2, 8)))
ART = f"""{ripples((60, 50), (280, 60))}{bed("#a8925f", "#7a6740")}{weed(30, 160)}{weed(416, 180)}{weed(434, 110, "#8fb85c")}{rock("r", 90, 290, .7)}
{edge("a", P, 0, 24, 18, far(MUD), side=-1, rays=3)}{fan("t", 44, 214, 180, 32, 40, far(MUD), 4)}{fan("d", 236, 164, 250, 32, 22, far(MUD), 3)}
{trunk("body", P, MUD, "#d9d3b4", blot, low=.95, deep=.48)}<path d="M388 214 C366 232 334 238 308 230" fill="none" stroke="#2f382d" stroke-width="5" stroke-linecap="round"/><path d="M386 216 C366 234 336 240 312 232 C330 252 368 250 384 230Z" fill="#c9c2a0"/>
{line("M372 194 C400 170 408 130 392 96 M364 190 C376 160 368 128 346 108", 5, "#4a5546")}{line("M356 246 q-2 18 -12 30 M340 248 q-4 16 -16 26 M368 244 q4 16 0 30", 4, "#d9d3b4")}
{fan("p", 270, 236, 130, 58, 48, MUD, 5)}{look(348, 192, 5, "#e0c86c", "#2f382d")}{fish("f", 418, 70, 190, .6, fur("#c9d3d9"))}"""
save(__file__, ART)
