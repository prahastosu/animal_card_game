"""Planctomycetes: budding, pear-shaped cells with room-like folds inside, holding hands by their stalks."""
from _germ import *


def pear(a, L, s, c, bud=False):
    return at(224, 168, a, line(f"M0 0 V{-L}", 6, "#a8743c") + at(0, -L, 0, (ball_germ(16, -92, 19, c, .3) if bud else "") + skin("M0 0 C-12 -14 -36 -26 -34 -52 C-32 -76 -14 -84 0 -84 C14 -84 32 -76 34 -52 C36 -26 12 -14 0 0Z", c, 5, line("M-20 -40 C-6 -54 6 -26 22 -40 M-22 -60 C-8 -72 4 -52 20 -64", 3.4, germ(c)[2]) + f'<circle cx="0" cy="-50" r="9" fill="#5a2a8f"/>'), s))


ART = f"""{close("#d3e3ee", "#e8f1f7")}{"".join(pear(a, L, .88, c, b) for a, L, c, b in ((0, 44, "#e87a9c", True), (52, 40, "#f0a05c", False), (104, 44, "#e87a9c", False), (156, 40, "#f0a05c", True), (206, 42, "#e87a9c", False), (256, 44, "#f0a05c", True), (308, 40, "#e87a9c", False)))}<circle cx="224" cy="168" r="14" fill="#c98a4c"/>{whip(40, 60, 20, 80, "#a83a5c", 7, 32)}{ball_germ(36, 58, 21, "#e87a9c", .4)}{whip(400, 262, -110, 74, "#b8662c", 7, 32)}{ball_germ(402, 276, 22, "#f0a05c", .4)}"""
save(__file__, ART)
