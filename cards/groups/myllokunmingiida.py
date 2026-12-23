"""Haikouichthys shoal: thumb-sized, jawless, among the first animals with a head and backbone."""
from _fish import *

P = [(-110, 0, 3), (-70, -2, 15), (-10, -4, 25), (50, -2, 24), (86, 2, 15), (104, 5, 8)]


def one(n, x, y, r, s, t):
    s_ = smooth(P)
    return at(x, y, r, edge(n + "d", P, 2, 40, 22, far(t), rays=3) + edge(n + "v", P, 2, 26, 13, far(t), side=-1, rays=3)
              + trunk(n, P, t, CREAM, line(" ".join(f"M{a - 5} {b - w} L{a + 5} {b} L{a - 5} {b + w}" for a, b, w in ((q[0], q[1], q[2]) for q in s_[6:30:4])), 2.6, t[2]) + "".join(f'<circle cx="{58 - i * 9}" cy="8" r="2.8" fill="{DARK}"/>' for i in range(5)))
              + eye(88, -3, 5, False) + line("M106 9 q-6 4 -12 2", 2.4), s)


ART = f"""{sea(24)}{bubbles(392, 92)}{one("c", 112, 116, -8, .7, STONE_FAR)}{one("b", 326, 238, -4, .8, STONE_FAR)}{one("a", 210, 176, -10, 1.45, STONE)}
{ground(tufts=())}{at(76, 292, 0, line("M0 0 C-4 -26 4 -40 -2 -62 M0 -20 C10 -30 14 -44 12 -56 M0 -24 C-12 -34 -16 -44 -16 -54", 7, "#8c826c"))}"""
save(__file__, ART)
