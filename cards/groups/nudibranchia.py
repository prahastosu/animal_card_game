"""Blue dragon, a sea slug that floats upside down, eats man o' war and wears its stings on its fingers."""
from _soft import *

BLU = ("#dff0ff", "#4f8fe0", "#26489c")
half = "".join(at(x, y, 0, shaded(n, tube((0, 0, 9), (24 * s, -5 * s, 8 * s)), *BLU) + "".join(f'<path d="{tube((22 * s, -4 * s, 3.5 * s), (22 * s + l * .55 * s * cos(radians(a)), -4 * s + l * .55 * s * sin(radians(a)), 5.5 * s), (22 * s + l * s * cos(radians(a)), -4 * s + l * s * sin(radians(a)), 1.4))}" fill="{"#2f5fc0" if i % 2 else "#6fb4f7"}"/>' for i, (a, l) in enumerate(((-74, 46), (-54, 58), (-36, 66), (-18, 70), (0, 66), (18, 56), (38, 44))))) for n, x, y, s in (("a1", 12, -58, 1.15), ("a2", 11, 0, .85), ("a3", 8, 46, .55)))
P = [(0, -96, 13), (0, -62, 19), (0, -10, 15), (0, 44, 11), (0, 100, 6), (0, 150, 2)]
ART = f"""{water("#2f7ab8")}{line("M20 40 q30 -16 60 0 t60 0 M310 40 q30 -16 60 0 t60 0 M10 280 q30 -16 60 0 t60 0 M320 296 q30 -16 60 0 t60 0", 5, "#5f9cd0")}{at(74, 170, 0, '<ellipse rx="34" ry="20" fill="#8fa8f0"/><path d="M-26 -6 C-10 -26 14 -26 28 -8 Z" fill="#e8a0d9"/>' + line("M-16 18 q-8 12 0 24 M0 20 q8 14 0 28 M16 18 q-6 12 2 26", 4, "#3f56b8"))}
{at(262, 178, -38, f'''{flip(half)}{shaded("body", tube(*P), *BLU, line("M-5 -90 C-9 -40 -5 40 0 130 M5 -90 C9 -40 5 40 0 130", 5, "#26489c"))}{line("M-7 -106 l-6 -10 M7 -106 l6 -10", 5, "#26489c")}''', .96)}"""
save(__file__, ART)
