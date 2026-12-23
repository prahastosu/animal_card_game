"""Grapes heavy on the vine, a tendril feeling for something to hold."""
from _plant import *


def vine_leaf(x, y, r, s, c):
    return at(x, y, r, f'<path d="M0 0 C-16 20 -44 22 -52 6 L-74 0 L-66 -18 L-84 -36 L-62 -46 L-60 -70 L-38 -66 L-30 -84 L-16 -80 L0 -110 L16 -80 L30 -84 L38 -66 L60 -70 L62 -46 L84 -36 L66 -18 L74 0 L52 6 C44 22 16 20 0 0Z" fill="{c}"/><path d="M0 0 V-110 L16 -80 L30 -84 L38 -66 L60 -70 L62 -46 L84 -36 L66 -18 L74 0 L52 6 C44 22 16 20 0 0Z" fill="{mix(c, "#10261a", .18)}"/>' + line("M0 0 V-94 M0 0 L-48 -56 M0 0 L48 -56 M0 0 L-58 -4 M0 0 L58 -4 M0 -46 L-16 -66 M0 -46 L16 -66 M-26 -30 L-56 -34 M26 -30 L56 -34", 3.4, mix(c, "#ffffff", .4)), s)


rows = ((150, 5), (178, 6), (206, 5), (234, 4), (260, 3), (286, 2), (308, 1))
grapes = "".join(ball(f"g{j}{i}", 232 + (i - (n - 1) / 2) * 31, y, 18.5, fur(("#6a3f8f", "#7a4a9c", "#5f387f")[(i + j) % 3])) for j, (y, n) in enumerate(rows) for i in range(n))
TW = [(-10, 60), (100, 84), (232, 64), (340, 86), (460, 60)]
ART = f"""{close("#f0e4c9", "#f9f2e2")}{vine_leaf(82, 100, 196, 1.05, "#5f9c45")}{vine_leaf(372, 96, 166, 1.1, "#5f9c45")}{stalk(TW, 14, "#7a5a40")}{line("M232 66 V140", 8, "#8a8a3c")}{grapes}{vine_leaf(176, 84, 224, .74, "#7fb854")}{vine_leaf(300, 78, 12, .66, "#7fb854")}{line("M350 84 C380 120 400 150 386 176 C374 196 352 184 362 168 C372 156 390 170 380 184 M390 156 C404 190 420 200 416 230", 4, "#8fae4c")}"""
save(__file__, ART)
