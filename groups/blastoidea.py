"""Pentremites, sea buds on stalks: each nut-shaped cup carries five petal grooves fringed with hair-fine arms."""
from _soft import *


def bud(n, x, y, h, s, r=0):
    stem = [(0, 40, 6), (4, 40 + h * .5, 6), (-4, 40 + h, 7)]
    hair = line(" ".join(f"M{f * 40:.0f} {-34 + 40 * abs(f):.0f} C{f * 60:.0f} {-66 + 26 * abs(f):.0f} {f * 74:.0f} {-84 + 18 * abs(f):.0f} {f * 92:.0f} {-112 + 60 * abs(f):.0f}" for f in (-1, -.8, -.6, -.4, -.2, 0, .2, .4, .6, .8, 1)), 4, "#b7ad9b")
    petal = lambda dx, w, k: f'<path d="M{dx * .25:.0f} -46 C{dx - w} -24 {dx - w} 4 {dx} 26 C{dx + w} 4 {dx + w} -24 {dx * .25:.0f} -46Z" fill="#d9d2c3" stroke="#6b6250" stroke-width="3"/>' + line(f"M{dx * .4:.0f} -36 Q{dx * 1.02:.0f} -10 {dx} 20", 2.6, "#6b6250")
    return at(x, y, r, shaded(n + "s", tube(*stem), *HORN, rings(stem, 2, 1, "#6b6250")) + hair + shaded(n, "M0 -50 C26 -48 46 -20 46 6 C44 28 20 42 0 46 C-20 42 -44 28 -46 6 C-46 -20 -26 -48 0 -50Z", *STONE, petal(0, 11, 0) + petal(32, 7, 0) + petal(-32, 7, 0)), s)


ART = f"""{sea(22)}{bubbles(410, 50)}{ground(tufts=())}{bud("b", 88, 186, 92, 1, -5)}{bud("c", 368, 176, 98, 1.02, 5)}{bud("a", 228, 172, 72, 1.2)}{bud("d", 152, 262, 24, .56)}{bud("e", 306, 266, 24, .5)}"""
save(__file__, ART)
