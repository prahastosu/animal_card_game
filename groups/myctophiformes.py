"""Lanternfish in the dark, belly lights switched on so nothing below can see its shadow."""
from _fish import *

INDIGO = fur("#4a6a94")


def lantern(n, x, y, r, s, t):
    P = [(-108, 0, 8), (-64, 0, 20), (0, 0, 38), (52, 0, 42), (84, 4, 30)]
    lights = "".join(f'<circle cx="{a}" cy="{b}" r="8" fill="#7fe8f0" fill-opacity=".3"/><circle cx="{a}" cy="{b}" r="4" fill="#d9fbff"/>' for a, b in ((-86, 8), (-68, 12), (-48, 18), (-28, 23), (-8, 28), (12, 32), (32, 34), (52, 34), (-20, 6), (10, 8), (38, 14)))
    return at(x, y, r, caudal(n + "t", -104, 0, 0, 44, 40, 40, .4, far(t), 5) + fan(n + "d", 0, -32, 236, 40, 40, far(t), 5) + fan(n + "a", -30, 26, 128, 34, 32, far(t), 4)
              + shaded(n, tube(*P), *t, "".join(line(f"M{a + k % 2 * 9} {b} q8 6 0 12", 2, t[2]) for k, b in enumerate((-24, -12, 0)) for a in range(-70, 40, 18)) + line("M44 -44 C32 -20 32 16 46 40", 3, t[2])) + lights
              + fan(n + "p", 34, 14, 146, 36, 22, t, 3) + line("M112 12 C96 20 80 22 64 18", 3, "#1c2b4a") + look(82, -8, 15, "#c9e8f0", "#1c2b4a"), s)


ART = f"""{deep("#0f1a33", "#4f6a9a")}{lantern("c", 98, 82, -8, .52, fur("#38507a"))}{lantern("b", 330, 266, -6, .6, fur("#38507a"))}{lantern("a", 226, 172, -8, 1.3, INDIGO)}"""
save(__file__, ART)
