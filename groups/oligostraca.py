"""Seed shrimp: a crustacean shut inside two tiny shells, rowing along with its antennae."""
from _bug import *

SEED = fur("#d9a45c")


def seed(n, x, y, r, s):
    return at(x, y, r, line("M96 22 C126 10 146 24 158 46 M92 34 C116 34 130 50 138 70 M98 12 C126 -8 148 -6 170 2 M154 40 l14 -2 M156 44 l10 10 M160 0 l12 -10", 6, "#b87a34") + line("M20 62 q4 22 -8 34 M42 60 q8 20 0 34 M-54 60 q-10 18 -28 24", 6, "#b87a34")
              + shaded(n, "M-104 10 C-104 -44 -60 -74 0 -74 C62 -74 106 -40 106 8 C106 46 70 66 40 66 C16 66 6 58 -14 60 C-60 74 -104 54 -104 10Z", *SEED, spots([(-60, -20, 9), (-30, -44, 7), (-20, -4, 8), (-66, 18, 7), (12, -30, 8), (24, 14, 7), (56, 34, 6), (-34, 34, 6)], "#b87f3c") + shine("M-74 -26 C-58 -50 -34 -58 -8 -60", 9, .45)) + facet(66, -14, 11, 11, "#2b1c10"), s)


ART = f"""<rect width="448" height="333" fill="#b4dccb"/>{weed(36, 190)}{weed(60, 110, "#8fb85c")}{weed(416, 150)}{weed(394, 90, "#8fb85c")}{seed("b", 92, 74, 14, .38)}{seed("c", 350, 262, -20, .34)}{seed("a", 204, 176, -10, 1.02)}{bubbles(392, 80, "#ffffff")}"""
save(__file__, ART)
