"""Mycoplasma: no cell wall, hardly any genes, so small that a normal bacterium looks like a whale beside it."""
from _germ import *

wob = lambda x, y, r, n, p, c="#e88a5c": skin(lobes(x, y, r, n, .13, 1, p), c, 5, grains(x, y, r * .7, r * .7, 9, 2.6, germ(c)[2]) + dna(x, y, r / 58, p * 40))
ART = f"""{close("#dfe9e4", "#f0f6f3")}{rod([(250, 380, 116), (360, 250, 116), (540, 130, 116)], "#8fb0d9", 0, 0, 5)}{dna(384, 268, 2.1, -44, "#4f6fa8")}{grains(380, 260, 80, 70, 22, 5, "#5f7fb0")}{wob(116, 100, 46, 3, 0)}{wob(220, 70, 36, 4, 1)}{wob(70, 220, 40, 3, 2)}{wob(170, 184, 42, 5, .5)}{wob(140, 290, 28, 4, 2.4)}{wob(306, 48, 24, 3, 1.4)}{wob(40, 40, 20, 3, .4)}"""
save(__file__, ART)
