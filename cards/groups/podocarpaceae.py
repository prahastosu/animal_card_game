"""Plum pine: strappy leaves and the podocarp trick, a hard seed sitting on a swollen, bird-tempting red foot."""
from _plant import *

TW = [(-10, 70), (110, 96), (230, 90), (350, 112), (460, 96)]
fruit = lambda n, x, y, r, s: at(x, y, r, line("M0 0 V22", 5, "#7fae4c") + ball(n + "a", 0, 48, 25, fur("#c9304a"), 28) + ball(n + "b", 0, 92, 17, fur("#4f8f7a"), 20), s)
ART = f"""{close("#e6dccb", "#f3ecdf")}{sprig(TW, lambda x, y, r, t: foliage(x, y, r, 118, 19, "#4f8f42" if t * 40 % 2 < 1 else "#3f7a3c", "strap", 0), 4, 2, lean=62)}{stalk(TW, 11, "#7a6a3c")}{fruit("a", 150, 98, 8, 1.15)}{fruit("b", 226, 92, -4, 1.4)}{fruit("c", 306, 104, -10, 1.1)}"""
save(__file__, ART)
