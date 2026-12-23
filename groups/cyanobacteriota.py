"""Cyanobacteria: a corkscrew of Spirulina and beaded Nostoc bubbling out the oxygen we breathe."""
from _germ import *

G = "#3f9c8a"
coil_ = [(x, 104 + 40 * sin((x - 40) / 27), 13) for x in range(-10, 470, 14)]
beads = [(40 + i * 30, 236 + 26 * sin(i * .62)) for i in range(13)]
bub = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity=".35" stroke="#fff" stroke-width="3"/>'
ART = f"""{water("#bfe6e0", "#a6d9d0")}{rod(coil_, G)}{rings(coil_, 6, 2, "#26695c", 4, 326, .7, -.7)}{"".join(ball_germ(x, y, 24 if i % 6 == 3 else 19, "#e0b84c" if i % 6 == 3 else "#4fa86a", 0, 0 if i % 6 == 3 else 7) for i, (x, y) in enumerate(beads))}{"".join(bub(x, y, r) for x, y, r in ((70, 180, 9), (92, 158, 6), (190, 178, 11), (214, 154, 7), (300, 186, 8), (322, 164, 12), (396, 174, 7), (412, 40, 9), (250, 36, 7), (60, 36, 8), (150, 40, 6), (340, 34, 6)))}"""
save(__file__, ART)
