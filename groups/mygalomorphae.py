"""Tarantula on the night path: eight stout hairy legs with orange knees."""
from _bug import *

BR = fur("#5a4034")
rows = [[(20, -38), (52, -98), (84, -116), (98, -142)], [(26, -26), (84, -58), (124, -52), (156, -72)], [(26, -12), (84, 6), (122, 26), (152, 28)], [(20, 0), (58, 48), (90, 88), (106, 126)]]
hairs = lambda p: " ".join(f"M{a + (c - a) * t:.0f} {b + (d - b) * t:.0f} l{s * (d - b) * .16:.0f} {-s * (c - a) * .16:.0f}" for (a, b), (c, d) in zip(p, p[1:]) for t in (.3, .6, .9) for s in (1, -1))
half = "".join(line(hairs(p), 3, BR[2]) for p in rows) + legs(rows, 21, BR) + "".join(line(f"M{p[1][0]} {p[1][1]} L{p[1][0] + (p[2][0] - p[1][0]) * .5:.0f} {p[1][1] + (p[2][1] - p[1][1]) * .5:.0f}", 13, "#e8843c") for p in rows) + legs([[(10, -50), (30, -84), (26, -104)]], 13, BR) + shaded("jaw", tube((8, -50, 9), (9, -70, 8)), *BR)
tufts = line(" ".join(f"M{52 * cos(radians(a)):.0f} {70 + 60 * sin(radians(a)):.0f} l{9 * cos(radians(a)):.0f} {10 * sin(radians(a)):.0f}" for a in range(-30, 215, 12)), 3.4, BR[2])
ART = f"""{floor()}{leaf(30, 60, 20, 1.4, "#c98a4a", "#94602c")}{leaf(400, 300, 200, 1.4, "#b87a40", "#865226")}{at(224, 162, 24, f'''{flip(half)}{tufts}{oval("abdomen", 0, 70, 50, 58, BR)}{oval("chest", 0, -22, 38, 42, fur("#8a6448"), line("M0 -8 L-22 -26 M0 -8 L22 -26 M0 -8 L-28 6 M0 -8 L28 6 M0 -8 L-14 28 M0 -8 L14 28", 3.4, "#5a4034"))}<g fill="#17110d"><circle cx="-6" cy="-52" r="4"/><circle cx="6" cy="-52" r="4"/></g>''', .84)}"""
save(__file__, ART)
