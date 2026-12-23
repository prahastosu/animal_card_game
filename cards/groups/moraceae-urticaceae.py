"""Figs: hundreds of flowers hidden inside each fruit, visited by a wasp no bigger than a comma."""
from _plant import *

fig = lambda n, x, y, r, s: at(x, y, r, line("M0 -74 V-92", 11, "#7a8a4c") + shaded(n, "M0 -80 C10 -62 58 -30 56 14 C54 46 26 60 0 60 C-26 60 -54 46 -56 14 C-58 -30 -10 -62 0 -80Z", *fur("#6a3f6a"), line("M0 -76 C-10 -30 -30 10 -24 56 M0 -76 C10 -30 30 10 24 56 M0 -76 V58", 3.4, "#8a5f8a") + shine("M-38 8 C-38 -12 -28 -28 -18 -38", 8, .35)), s)
half = lambda x, y, r, s: at(x, y, r, '<path d="M0 -80 C10 -62 58 -30 56 14 C54 46 26 60 0 60 C-26 60 -54 46 -56 14 C-58 -30 -10 -62 0 -80Z" fill="#6a3f6a"/><path d="M0 -70 C10 -54 49 -26 48 14 C46 40 24 52 0 52 C-24 52 -46 40 -48 14 C-49 -26 -10 -54 0 -70Z" fill="#f7ecd0"/><path d="M0 -40 C10 -30 38 -14 37 14 C36 34 20 42 0 42 C-20 42 -36 34 -37 14 C-38 -14 -10 -30 0 -40Z" fill="#d9486a"/>' + "".join(line(f"M{30 * cos(radians(a)):.0f} {12 + 26 * sin(radians(a)):.0f} L{13 * cos(radians(a)):.0f} {12 + 11 * sin(radians(a)):.0f}", 4, "#f7a8b8") + f'<circle cx="{12 * cos(radians(a)):.0f}" cy="{12 + 10 * sin(radians(a)):.0f}" r="3" fill="#f7e07c"/>' for a in range(0, 360, 30)), s)


def fig_leaf(x, y, r, s, c):
    return at(x, y, r, f'<path d="M0 0 C-18 14 -44 6 -46 -14 C-70 -14 -88 -34 -78 -54 C-64 -66 -46 -52 -38 -44 C-56 -70 -58 -100 -36 -108 C-18 -106 -14 -84 -12 -72 C-20 -104 -14 -138 0 -146 C14 -138 20 -104 12 -72 C14 -84 18 -106 36 -108 C58 -100 56 -70 38 -44 C46 -52 64 -66 78 -54 C88 -34 70 -14 46 -14 C44 6 18 14 0 0Z" fill="{c}"/>' + line("M0 0 V-126 M0 -10 L-62 -44 M0 -10 L62 -44 M0 -20 L-36 -92 M0 -20 L36 -92", 4, mix(c, "#ffffff", .4)), s)


ART = f"""{close("#e6e3cc", "#f4f2e4")}{fig_leaf(92, 170, -34, 1.05, "#4f8f42")}{fig_leaf(356, 150, 30, 1.08, "#4f8f42")}{line("M-10 56 C120 40 330 60 460 30", 17, "#8a7a60")}{fig_leaf(230, 76, 176, .5, "#6fae4c")}{fig("f1", 164, 160, 6, 1.05)}{fig("f2", 296, 158, -8, .96)}{half(232, 246, 0, 1.12)}{fig("f3", 370, 280, 76, .62)}{at(312, 262, 20, '<ellipse cx="-6" cy="-9" rx="11" ry="5" fill="#dfe9f0" transform="rotate(30)"/><ellipse rx="10" ry="4.500" fill="#2a1f1a"/><circle cx="-12" r="4.500" fill="#2a1f1a"/>' + line("M10 0 h12 M-15 -2 l-7 -6 M-3 4 l-3 7 M3 4 l3 7", 2, "#2a1f1a"))}"""
save(__file__, ART)
