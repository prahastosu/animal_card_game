"""Stonewort in a clear pond, ringed with whorls of branchlets and tiny orange fruiting bodies."""
from _plant import *


def chara(x, top, s, c):
    out = line(f"M{x} 320 L{x} {top}", 9 * s, c)
    for i, y in enumerate(range(int(top + 6), 300, int(38 * s))):
        g = s * min(1, .45 + i * .16)
        out += line(" ".join(f"M{x} {y} C{x + k * 14 * g:.0f} {y + 6 * g:.0f} {x + k * f * .8 * g:.0f} {y - h * .3 * g:.0f} {x + k * f * g:.0f} {y - h * g:.0f}" for k in (1, -1) for f, h in ((44, 34), (56, 14), (50, -8), (22, 40))), 6 * s, c)
        out += "".join(f'<circle cx="{x + k * 26 * g:.0f}" cy="{y - 4 * g:.0f}" r="{4.6 * s:.1f}" fill="#f0862c"/>' for k in (1, -1))
    return out


ART = f"""{water("#a9dbd0", "#97cfc2")}{ripples((40, 36), (340, 44))}{chara(74, 130, .7, "#5f9c6a")}{chara(374, 110, .76, "#5f9c6a")}{chara(150, 96, .9, "#4f9048")}{chara(300, 118, .9, "#4f9048")}{chara(224, 46, 1.12, "#6fae4c")}{bed("#cdb98a", "#a8946a")}{bubbles(180, 60, "#ffffff")}{fish("f", 410, 70, 186, .7, fur("#8fa8b8"))}"""
save(__file__, ART)
