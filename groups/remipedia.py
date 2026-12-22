"""Remipede, blind and venomous, swimming on its back through a flooded cave."""
from _bug import *

PALE = ("#ffffff", "#f3dfd0", "#c9a898")
P = [(40, 226, 7), (96, 244, 12), (160, 222, 15), (220, 172, 17), (282, 142, 17), (336, 138, 14)]
s = smooth(P)
rows = lambda d: "".join(at(round(x + nx * d * r * .8, 1), round(y + ny * d * r * .8, 1), round(degrees(atan2(ny * d, nx * d)) + d * -26 * (1 + .5 * sin(i * .7))), '<path d="M0 -5 C14 -8 28 -6 38 0 C28 6 14 6 0 5Z" fill="#e8c4b4"/><path d="M8 0 H32" stroke="#c9a08c" stroke-width="2"/>') for i, (x, y, r, nx, ny) in enumerate(s[3:44:2]))
ART = f"""{deep("#16283a", "#4a6a84")}<path d="M0 0 H448 V34 L420 74 L396 40 L350 52 L330 96 L308 46 L230 34 L200 80 L176 36 L110 44 L84 104 L58 40 L0 56Z" fill="#33495c"/><path d="M0 333 V306 L60 296 L88 262 L112 300 L250 308 L300 300 L330 250 L356 302 L448 292 V333Z" fill="#33495c"/>
{rows(1)}{rows(-1)}{line("M356 130 C384 112 404 116 426 96 M358 140 C386 140 400 156 424 158 M352 124 C366 104 376 98 384 82", 4, "#f3dfd0")}
{shaded("body", tube(*P), *PALE, line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} L{x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in s[3:44:2]), 2.6, "#c9a898"))}{oval("head", 344, 136, 22, 16, PALE)}{line("M354 150 q12 10 22 2 M346 152 q6 16 18 16", 6, "#d98a70")}"""
save(__file__, ART)
