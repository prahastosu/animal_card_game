"""Streptomyces growing like a tiny forest in soil, its coiled spore chains sweating antibiotic blue."""
from _germ import *


def curl(x, y, k, s, c):
    pts = [(x + k * (30 - i * 1.5) * s * sin(i * .52), y - i * 3.4 * s - (24 - i * 1.0) * s * (1 - cos(i * .52))) for i in range(20)]
    return "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{7.4 * s:.1f}" fill="{c}" stroke="{mix(c, "#2a1a3a", .35)}" stroke-width="2.500"/>' for a, b in pts)


stem = lambda x, y, y2, w=8: line(f"M{x} {y} C{x - 8} {(y + y2) // 2} {x + 8} {(y + y2) // 2} {x} {y2}", w, "#d9c9e6")
drop = lambda x, y, s: at(x, y, 0, '<path d="M0 -18 C-12 0 -14 8 0 14 C14 8 12 0 0 -18Z" fill="#3f7fe0"/><circle cx="-4" cy="4" r="3" fill="#cfe3ff"/>', s)
ART = f"""{close("#ece3d3", "#f7f1e6")}{stem(70, 260, 170)}{stem(150, 260, 140)}{stem(236, 260, 120)}{stem(320, 260, 150)}{stem(392, 260, 180)}{line("M150 200 C120 190 110 180 104 160 M320 200 C350 190 356 180 360 164 M236 190 C210 180 204 170 196 150", 7, "#d9c9e6")}
{curl(70, 172, 1, .8, "#a88ac9")}{curl(150, 142, -1, 1, "#9a78c0")}{curl(236, 122, 1, 1.12, "#a88ac9")}{curl(320, 152, -1, 1, "#9a78c0")}{curl(392, 182, 1, .8, "#a88ac9")}{shaded("soil", "M-10 343 V256 C100 238 330 242 458 260 V343Z", *fur("#7a5a40"))}{line("M70 256 C80 280 50 300 40 330 M70 258 C100 280 110 300 104 330 M150 254 C140 280 170 300 160 330 M236 252 C250 280 220 300 230 330 M150 254 C190 280 200 290 210 330 M320 254 C300 280 290 300 280 330 M320 254 C340 280 350 300 346 330 M392 258 C400 280 390 310 410 330", 6, "#e6d9f0")}{drop(112, 236, 1)}{drop(276, 232, 1.2)}{drop(196, 244, .8)}{drop(360, 240, .9)}"""
save(__file__, ART)
