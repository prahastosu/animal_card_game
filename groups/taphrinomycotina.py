"""Fission yeast: grows only at its tips, then splits straight down the middle; it taught us how cells divide."""
from _germ import *

Y = "#6fc0b0"
w = germ(Y)[2]
whole = at(196, 72, -8, rod([(-88, 0, 34), (88, 0, 34)], Y, 0, 1) + nucleus(0, 0, 21) + line("M-108 -14 q-10 14 0 28 M108 -14 q10 14 0 28", 5, "#e0604c"))
two = at(250, 168, -8, rod([(-104, 0, 35), (104, 0, 35)], Y, 0, 1) + nucleus(-62, 0, 19) + nucleus(62, 0, 19) + line("M-40 0 H40", 4, "#e0604c") + line("M0 -34 V34", 4, w))
cut_ = at(200, 270, -8, rod([(-104, 0, 35), (-32, 0, 35)], Y, 0, 1) + rod([(44, 0, 35), (116, 0, 35)], Y, 0, 1) + nucleus(-68, 0, 19) + nucleus(80, 0, 19) + f'<path d="M-6 -30 Q10 0 -6 30 M18 -30 Q2 0 18 30" fill="none" stroke="#f0b84c" stroke-width="6" stroke-linecap="round"/>')
arrow = lambda x, y: at(x, y, 0, line("M0 -14 C14 -6 14 8 4 18", 6, "#ffffff") + '<path d="M-8 12 L16 14 L0 32Z" fill="#fff"/>')
ART = f"""{close("#dbe3f0", "#c9d6e8")}{whole}{two}{cut_}{arrow(394, 96)}{arrow(404, 214)}{at(54, 172, 70, rod([(-22, 0, 17), (22, 0, 17)], Y, 0, 1) + nucleus(0, 0, 9))}{at(398, 300, 20, rod([(-20, 0, 16), (20, 0, 16)], Y, 0, 1) + nucleus(0, 0, 9))}"""
save(__file__, ART)
