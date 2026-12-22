"""Carnations: ruffled, pinked at the edge and named for the zigzag cut, not the colour."""
from _plant import *


def frill(r, n, c, depth=.1):
    p = [(r * (1 if i % 2 else 1 - depth) * (1 + .06 * sin(i * 1.7)) * cos(pi * i / n), r * (1 if i % 2 else 1 - depth) * (1 + .06 * sin(i * 1.7)) * sin(pi * i / n)) for i in range(n * 2)]
    return f'<path d="M{" L".join(f"{a:.1f} {b:.1f}" for a, b in p)}Z" fill="{c}"/>'


def carn(x, y, s, c, r=0):
    d = mix(c, "#5f0a24", .3)
    return at(x, y, r, '<path d="M-20 30 C-20 70 -12 90 0 92 C12 90 20 70 20 30Z" fill="#6fa06c"/><path d="M4 92 C14 88 20 70 20 30 H8 C12 56 10 78 4 92Z" fill="#4f7f54"/>' + at(0, 0, 0, frill(76, 26, d) + at(0, -5, 0, frill(68, 24, c)) + at(4, -9, 20, frill(52, 20, d)) + at(3, -13, 0, frill(45, 18, mix(c, "#ffffff", .16))) + at(-2, -14, 30, frill(31, 13, d)) + at(-2, -17, 0, frill(24, 11, mix(c, "#ffffff", .3))) + at(0, -18, 0, frill(11, 7, d)), 1, .86), s)


ART = f"""{close("#dce3ec", "#eef2f7")}{line("M224 180 C228 240 218 290 224 340 M104 220 C120 270 150 300 190 340 M348 210 C336 260 300 300 262 340", 8, "#6fa06c")}{"".join(foliage(x, y, r, 84, 11, "#7fae84", "lance", 0, bend=b) for x, y, r, b in ((222, 280, -52, -20), (222, 280, 52, 20), (136, 280, -60, -16), (136, 282, 50, 14), (318, 280, 58, 16), (320, 278, -44, -14)))}{carn(104, 150, .9, "#f7a8c0", -12)}{carn(348, 142, .94, "#fff0f3", 12)}{carn(224, 116, 1.24, "#e0304c")}"""
save(__file__, ART)
