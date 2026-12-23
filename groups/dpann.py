"""Nanoarchaeum: pinprick cells that can only live riding on a bigger archaeon."""
from _germ import *

nano = lambda a, r=19: (lambda x, y: ball_germ(round(x), round(y), r, "#e0504c", .26))(206 + 122 * cos(radians(a)), 172 + 122 * sin(radians(a)))
ART = f"""{close("#d9dfee", "#ecf0f8")}<circle cx="206" cy="172" r="108" fill="#5f6fae" fill-opacity=".28"/>{ball_germ(206, 172, 104, "#7f9ce0", 1.5, 34)}{"".join(nano(a) for a in (-150, -112, -70, -28, 12, 52, 98, 140, 178))}{ball_germ(388, 60, 19, "#e0504c", .26)}{ball_germ(410, 250, 19, "#e0504c", .26)}{ball_germ(366, 296, 17, "#e0504c", .22)}{line("M366 74 q-14 6 -24 18 M390 240 q-14 -8 -30 -10", 4, "#a83a4c")}"""
save(__file__, ART)
