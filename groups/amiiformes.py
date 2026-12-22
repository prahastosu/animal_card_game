"""Bowfin father guarding his cloud of fry: long rippling back fin, false eye on the tail."""
from _fish import *

MOSS = fur("#7a7a42")
P = [(82, 172, 15), (134, 174, 30), (206, 172, 40), (274, 174, 40), (326, 184, 28), (350, 190, 18)]
fry = "".join(at(x, y, r, f'<path d="M8 0 C2 -5 -6 -3 -14 0 C-6 3 2 5 8 0Z" fill="#26261a"/>') for x, y, r in ((286, 262, -10), (310, 250, 10), (332, 264, -5), (354, 252, 5), (376, 262, -12), (300, 278, 8), (322, 284, -8), (346, 276, 0), (370, 280, 10), (394, 272, -6), (390, 248, 12)))
ART = f"""{ripples((50, 60), (290, 56))}{bed("#b89f6c", "#8a7448")}{weed(28, 150)}{weed(424, 170)}{weed(406, 110, "#8fb85c")}
{fan("t", 90, 172, 178, 64, 84, fur("#8a8a4c"), 5)}<circle cx="70" cy="156" r="13" fill="#e8a03c"/><circle cx="70" cy="156" r="8" fill="#1c1c12"/>
{edge("d", P, 6, 36, lambda t: 22 + 5 * sin(t * 18), fur("#4f7a4c"), rays=3)}{edge("a", P, 8, 18, 22, fur("#4f7a4c"), side=-1, rays=3)}
{trunk("body", P, MOSS, "#e8dcae", "".join(line(f"M{x} {y} l9 7 l9 -7", 2.2, "#5a5a2c") for k, y in enumerate((152, 168, 184)) for x in range(110 + k % 2 * 10, 270, 20)), low=.95, deep=.46)}
{fan("p", 286, 198, 124, 50, 40, fur("#5f9a5c"), 5)}{fan("v", 204, 210, 122, 34, 26, fur("#5f9a5c"), 4)}{line("M288 140 C276 160 278 186 292 206 M362 198 C346 206 326 206 310 202", 3.2, "#44441f")}{line("M344 172 L300 164 M340 184 L304 182", 4, "#44441f")}{look(328, 170, 6.5, "#e8a03c", "#33331a")}{line("M364 184 l8 -4", 4, "#7a7a42")}{fry}"""
save(__file__, ART)
