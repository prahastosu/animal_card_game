"""Purple sea fan spread across the current, a sea pen standing quill-like beside it."""
from _soft import *


def twig(x, y, a, length, w):
    """Forking branches, flat like a fan."""
    if length < 13:
        return ""
    x2, y2 = x + length * cos(radians(a)), y + length * sin(radians(a))
    here = line(f"M{x:.0f} {y:.0f} L{x2:.0f} {y2:.0f}", round(w, 1), "#8a4ab0" if w > 5 else "#a868cc")
    return here + twig(x2, y2, a - 17, length * .84, w * .78) + twig(x2, y2, a + 19, length * .8, w * .76)


def pen(x, y, s):
    return at(x, y, 0, "".join(at(0, -30 - i * 17, 0, f'<path d="M0 0 C{k * 16} -20 {k * 34} -24 {k * w} -30 C{k * w * .8:.0f} -8 {k * 16} 6 0 8Z" fill="{"#f7a85c" if i % 2 else "#f0904c"}"/>') for i in range(8) for k in (1, -1) for w in (44 - abs(i - 3) * 5,)) + line("M0 14 V-172", 9, "#e07a3c"), s)


ART = f"""{water("#7cc4d9", "#6ab4ca")}{ripples((36, 40), (350, 50))}{twig(178, 306, -90, 56, 15)}{rock("r", 178, 300, .8)}{pen(368, 296, 1.05)}{pen(420, 300, .6)}{bed()}{fish("f", 330, 60, 188, .8, fur("#f7c93c"))}{fish("f2", 372, 84, 188, .6, fur("#f7c93c"))}"""
save(__file__, ART)
