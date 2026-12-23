"""Spiny dogfish hunting in a pack: white-spotted, with a venomous spine before each back fin."""
from _fish import *

GREY = fur("#6f7f8a")
P = [(-150, 0, 5), (-100, -2, 15), (-30, -4, 27), (50, -2, 28), (108, 2, 18), (146, 4, 6)]


def dog(n, x, y, r, s, t, full=True):
    return at(x, y, r, blade(n + "t1", -148, 0, -54, 20, 62, 6, far(t)) + blade(n + "t2", -150, 2, 6, 18, 28, 24, far(t), -1) + blade(n + "d1", 16, -28, 0, 34, 34, 22, far(t)) + blade(n + "d2", -84, -14, -4, 26, 26, 18, far(t))
              + (line("M34 -26 C32 -36 26 -46 20 -52 M-68 -14 C-70 -22 -74 -30 -78 -34", 5, "#f3ead8") if full else "") + trunk(n, P, t, "#eef0ec" if full else None, (dots(P, 5, 3.4, "#f4f7f8", .45, 10, 40) + gills(70, 4, 24, "#3f4c55", 5, 7)) if full else "", low=.95, deep=.5)
              + fan(n + "p", 44, 20, 130, 52, 28, t, 0) + fan(n + "v", -58, 12, 138, 24, 16, t, 0) + ((line("M128 12 q-10 6 -20 4", 3, "#3f4c55") + look(112, -3, 6.5, "#8fe0b0", "#2f3a42")) if full else ""), s)


ART = f"""<rect width="448" height="333" fill="#8fbfce"/>{dog("c", 136, 74, 6, .62, fur("#7aa4b4"), False)}{dog("b", 326, 262, 6, .72, fur("#7aa4b4"), False)}{dog("a", 238, 170, 4, 1.08, GREY)}
{"".join(fish(f"f{i}", x, y, 10, .55, fur("#e6ecef")) for i, (x, y) in enumerate(((410, 90), (386, 66), (420, 58), (360, 88))))}{ripples((40, 270), (240, 40), colour="#b9dbe4")}"""
save(__file__, ART)
