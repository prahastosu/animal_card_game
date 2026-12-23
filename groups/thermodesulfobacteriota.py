"""Desulfovibrio breathing sulfate in black mud, rusting away a sunken anchor as it goes."""
from _germ import *


def vib(x, y, r, s=1):
    return at(x, y, r, whip(52, 18, 24, 90, "#7a5a1c", 8, 36) + rod([(-52, 16, 19), (-18, -6, 22), (20, -6, 22), (52, 16, 19)], "#e0a83c", .75, 1), s)


bub = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f0e07c" fill-opacity=".35" stroke="#f0e07c" stroke-width="3"/>'
anchor = at(330, 196, 22, line("M0 -84 V60 M-34 -56 H34 M-62 10 C-56 56 -20 68 0 68 C20 68 56 56 62 10", 17, "#8a4a2c") + '<circle cy="-98" r="16" fill="none" stroke="#8a4a2c" stroke-width="10"/><path d="M-80 22 L-62 -8 L-44 24Z M80 22 L62 -8 L44 24Z" fill="#8a4a2c"/>' + spots([(-2, -30, 6), (4, 10, 7), (-40, 46, 6), (36, 50, 7), (0, 60, 5), (20, -56, 5), (-4, -70, 4)], "#e08a4c"))
ART = f"""<rect width="448" height="333" fill="#4f7480"/><path d="M0 116 C120 98 320 104 448 122 V333 H0Z" fill="#2f2c33"/><path d="M0 116 C120 98 320 104 448 122 V136 C320 118 120 112 0 130Z" fill="#4a4550"/>{anchor}{vib(110, 178, -14, 1.1)}{vib(200, 268, 10, .95)}{vib(66, 284, 40, .72)}{bub(150, 80, 10)}{bub(172, 50, 7)}{bub(210, 74, 6)}{bub(90, 50, 8)}{bub(260, 40, 9)}{bub(60, 90, 6)}{bub(290, 90, 6)}{bub(236, 150, 7)}{bub(240, 196, 5)}"""
save(__file__, ART)
