"""Eusthenopteron: three-pronged tail, and arm bones hidden inside its front fins."""
from _fish import *

P = [(-112, 0, 12), (-60, 0, 27), (10, 0, 36), (76, 0, 35), (120, 4, 25), (148, 10, 12)]


def one(n, x, y, r, s, t):
    prong = lambda k, a, l, w: fan(n + k, -108, 0, a, l, w, far(t), 4)
    return at(x, y, r, prong("t1", 208, 74, 46) + prong("t2", 152, 74, 46) + prong("t3", 180, 80, 26) + fan(n + "d1", -10, -28, 218, 44, 34, far(t), 4) + fan(n + "d2", -58, -20, 214, 42, 34, far(t), 4) + fan(n + "a", -58, 20, 146, 42, 34, far(t), 4)
              + trunk(n, P, t, CREAM, "".join(line(f"M{a} {b} q7 7 0 14", 2.2, t[2]) for k, b in enumerate((-24, -10, 4)) for a in range(-80 + k % 2 * 9, 66, 18)), low=.96, deep=.45)
              + fan(n + "pf", 48, 38, 118, 40, 34, t, 4) + shaded(n + "p", tube((60, 18, 14), (46, 42, 9)), *t) + fan(n + "vf", -16, 38, 124, 32, 28, t, 3) + shaded(n + "v", tube((-4, 24, 11), (-16, 40, 7)), *t)
              + line("M78 -34 C66 -10 68 14 80 34 M160 12 C140 24 118 26 98 22", 3) + eye(124, -8, 6, False), s)


ART = f"""{sea(28)}{bubbles(410, 90)}{ground(tufts=())}{weed(30, 100, "#a39982")}{weed(424, 130, "#a39982")}{one("b", 142, 92, 6, .56, STONE_FAR)}{one("a", 226, 184, -8, 1.12, STONE)}{fish("f1", 392, 214, 10, .7)}{fish("f2", 408, 246, 6, .6)}"""
save(__file__, ART)
