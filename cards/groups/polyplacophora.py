"""Chiton clamped to a wave-beaten rock: eight plates in a leathery belt, with teeth of iron underneath."""
from _soft import *

GRN = fur("#5f8f7f")
plates = "".join(shaded(f"p{i}", f"M{-w} {y + 14} C{-w * .8:.0f} {y - 12} {-w * .3:.0f} {y - 22} 0 {y - 26} C{w * .3:.0f} {y - 22} {w * .8:.0f} {y - 12} {w} {y + 14} C{w * .7:.0f} {y + 40} {-w * .7:.0f} {y + 40} {-w} {y + 14}Z", *GRN,
                 line(f"M{-w * .72:.0f} {y + 6} C{-w * .5:.0f} {y - 8} {-w * .2:.0f} {y - 14} 0 {y - 16} C{w * .2:.0f} {y - 14} {w * .5:.0f} {y - 8} {w * .72:.0f} {y + 6}", 3, "#a8d0bc") + line(f"M0 {y - 26} V{y + 34}", 4, "#e8a05c"))
                 for i in range(8) for w, y in ((round(62 * sin(pi * (i + 1.7) / 10.4) ** .6), 104 - i * 28),))
ART = f"""{floor(("#8f979c", "#7a8288", "#a6aeb3"))}{at(66, 64, 0, '<path d="M-60 -40 C0 -60 50 -20 30 20 C10 50 -40 30 -70 40Z" fill="#7fa05c"/>')}{at(396, 280, 0, '<path d="M60 60 C-20 60 -50 20 -20 -20 C10 -44 40 -20 70 -30Z" fill="#7fa05c"/>')}{line("M30 210 l12 12 l12 -12 l12 12 l12 -12 l12 12 M44 238 l12 12 l12 -12 l12 12 l12 -12", 5, "#b9c2a4")}
{at(228, 168, 58, shaded("belt", "M0 -150 C58 -150 94 -86 94 0 C94 86 58 146 0 146 C-58 146 -94 86 -94 0 C-94 -86 -58 -150 0 -150Z", *fur("#c98a5c"), line(" ".join(f"M{78 * cos(radians(a)):.0f} {124 * sin(radians(a)):.0f} L{100 * cos(radians(a)):.0f} {156 * sin(radians(a)):.0f}" for a in range(0, 360, 9)), 7, "#96603a")) + plates, 1.02)}"""
save(__file__, ART)
