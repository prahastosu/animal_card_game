"""Yew: poison in every part except the soft red cup around the seed."""
from _plant import *

nd = lambda pts, L: sprig(pts, lambda x, y, r, t: foliage(x, y, r, L * (1 - t * .45), 11, "#2f6a42" if round(t * 60) % 4 < 2 else "#3f7a4c", "strap", 0, rib="#8fbc8a"), 1, 1, lean=66) + stalk(pts, 7, "#7a5a3c")
aril = lambda n, x, y, s=1: at(x, y, 0, line("M0 -26 V-14", 4, "#7a8a3c") + shaded(n, "M-22 -4 C-22 -22 22 -22 22 -4 C24 16 14 26 0 26 C-14 26 -24 16 -22 -4Z", *fur("#e0303c")) + '<ellipse cy="19" rx="13" ry="7" fill="#8a1420"/><ellipse cy="19" rx="8" ry="5" fill="#3f4a2c"/>' + shine("M-14 -2 C-14 -9 -10 -12 -4 -13", 4, .55), s)
ART = f"""{close("#dfe6d6", "#eff3e9")}{nd([(-10, 40), (90, 90), (190, 120), (280, 128)], 52)}{nd([(460, 30), (380, 100), (300, 160), (230, 196)], 52)}{nd([(-10, 190), (70, 220), (150, 256), (220, 300)], 48)}{aril("a", 150, 154, 1.35)}{aril("b", 218, 172, 1.5)}{aril("c", 332, 188, 1.35)}{aril("d", 92, 270, 1.2)}{aril("e", 276, 222, 1.1)}"""
save(__file__, ART)
