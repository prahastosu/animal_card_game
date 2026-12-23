"""Cooksonia and Rhynia: bare forking stems tipped with spore cups, no leaves, no roots, barely ankle high."""
from _plant import *


def fork(x, y, a, length, w, depth):
    x2, y2 = x + length * cos(radians(a)), y + length * sin(radians(a))
    here = line(f"M{x:.0f} {y:.0f} Q{(x + x2) / 2 + 4:.0f} {(y + y2) / 2:.0f} {x2:.0f} {y2:.0f}", w, "#a39982" if w > 7 else "#8c826c")
    if not depth:
        return here + at(x2, y2, a + 90, '<path d="M-5 4 C-8 -8 -20 -14 -20 -24 C-10 -32 10 -32 20 -24 C20 -14 8 -8 5 4Z" fill="#766d59"/><ellipse cy="-25" rx="20" ry="7" fill="#d9d2c3"/>', .95)
    return here + fork(x2, y2, a - 24, length * .74, w * .84, depth - 1) + fork(x2, y2, a + 22, length * .78, w * .84, depth - 1)


ART = f"""{outdoors("#e6e2da", "#d0cabd", "#b7ad9b", "#a39982")}{fork(80, 300, -98, 62, 7, 1)}{fork(372, 300, -84, 66, 7, 1)}{fork(140, 300, -94, 56, 7, 1)}{fork(224, 304, -90, 104, 11, 2)}{fork(312, 302, -90, 52, 7, 1)}<path d="M0 322 C80 312 130 330 190 322 C260 312 330 330 448 318 V333 H0Z" fill="#8c826c"/>"""
save(__file__, ART)
