"""Stenodictya, six-winged at first glance: two banded pairs and a tiny extra pair, plus a sucking beak."""
from _bug import *

P = [(0, -30, 17), (0, 20, 17), (0, 70, 13), (0, 110, 7)]
fore = "M12 -34 C60 -66 128 -78 168 -58 C178 -42 160 -26 132 -20 C90 -10 44 -8 14 -14Z"
hind = "M12 -14 C60 -6 122 4 156 34 C160 52 138 62 112 58 C66 50 30 26 12 8Z"
bar = lambda d: f'<path d="{d}" fill="#a39982" fill-opacity=".85"/>'
half = glass(hind, "", "#f3f1ed", "#776c57", 1) + bar("M52 -4 L74 0 L66 40 L46 28Z M98 4 L120 14 L108 57 L86 53Z") + line("M14 -4 C70 6 120 24 154 44 M14 2 C50 26 90 44 126 56", 2, "#776c57") + glass(fore, "", "#f3f1ed", "#776c57", 1) + bar("M56 -58 L78 -66 L84 -12 L58 -9Z M108 -71 L130 -70 L134 -21 L112 -16Z") + line("M14 -28 C70 -50 130 -58 170 -50 M14 -20 C70 -28 130 -36 164 -38", 2, "#776c57") \
    + shaded("lobe", "M10 -46 C24 -66 42 -66 48 -54 C46 -40 26 -34 10 -36Z", *STONE) + line("M4 112 C10 144 24 160 28 178", 4, "#766d59")
ART = f"""{floor(DUST)}{leaf(20, 300, -30, 1.8, "#b7ad9b", "#8c826c")}{leaf(420, 40, 150, 1.8, "#b7ad9b", "#8c826c")}
{at(226, 164, -24, f'''{flip(half)}{line("M0 -76 V-116", 6, "#554d40")}{line("M-6 -78 C-16 -100 -30 -108 -44 -106 M6 -78 C16 -100 30 -108 44 -106", 3, "#766d59")}{shaded("body", tube(*P), *STONE, line(" ".join(f"M-20 {y} q20 8 40 0" for y in range(-20, 112, 15)), 3.4, MARK))}{oval("chest", 0, -40, 17, 18, STONE)}{oval("head", 0, -66, 13, 13, STONE)}{facet(-11, -70, 6, 7, "#3b3529")}{facet(11, -70, 6, 7, "#3b3529")}''', 1.1)}"""
save(__file__, ART)
