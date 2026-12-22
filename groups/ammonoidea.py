"""Dactylioceras: a rope-ribbed coil cruising the Jurassic sea, with a fossil of its kin in the mud below."""
from _soft import *

shell, (lx, ly, lr) = coil("shell", 190, 136, 112, 1.8, 4.6, 74, STONE, 24, "#6b6250", turn=-1)
arms = "".join(arm(lx + 32, ly - 14 + i * 6, -.42 + i * .2, [.004 * k, .015 * k, -.03 * k, -.05 * k], 112 - abs(i - 3) * 8, 7.5, ("#c2b9a4", "#a39982")[i % 2], 0) for i in range(7) for k in (1 if i > 3 else -1,))
fossil, _ = coil("fossil", 0, 0, 40, 1.8, 3.4, 74, HORN, 18)
ART = f"""{sea(22)}{bubbles(60, 60)}{ground(tufts=())}{at(84, 300, 0, fossil, 1, .5)}{arms}{shaded("face", tube((lx - 6, ly + 2, 24), (lx + 22, ly - 6, 27), (lx + 44, ly - 10, 17)), *HORN)}{shell}{eye(lx + 28, ly - 12, 11)}{fish("f", 370, 90, 186, .8)}"""
save(__file__, ART)
