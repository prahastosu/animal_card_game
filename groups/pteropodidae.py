"""Flying fox hanging from a fruit tree by its feet, wrapped in leathery wings, with a fox's face."""
from _mammal import *

FUR = fur("#c9702e")
WING = ("#6e5a55", "#463733", "#2b211f")
BR = "M0 34 C110 20 220 36 320 24 C380 16 420 20 448 12 V40 C400 50 350 52 300 54 C200 62 100 54 0 66Z"
mango = lambda x, y, s=1.0: at(x, y, 0, line("M0 -42 C2 -30 2 -24 0 -16", 3, "#5a8a38") + shaded(f"m{x}", "M0 -18 C18 -16 24 6 14 22 C4 34 -14 28 -18 10 C-20 -6 -12 -18 0 -18Z", "#f6cf6a", "#eda63a", "#c26f22"), s)
half = f"""{shaded("w", "M-4 -52 C34 -54 58 -18 58 30 C56 88 30 128 0 140 C-8 90 -10 0 -4 -52Z", *WING, line("M14 -40 C36 0 34 70 8 128 M26 -32 C52 6 48 70 20 116", 2.600, "#6e5a55"))}{claw(26, 128, 60, 14, 4, "#2b211f")}"""
ART = f"""{mango(72, 100)}{mango(108, 90, .9)}{mango(372, 88)}{shaded("br", BR, "#a5814f", "#86643c", "#5f4526", line("M40 46 q80 -8 150 0 M260 42 q70 0 150 -10", 3, "#6f4f31"))}{leaf(56, 52, 60, 1.1)}{leaf(120, 50, 110, 1)}{leaf(394, 40, 50, 1.2)}{leaf(340, 44, 120, 1)}
{"".join(line(f"M{x} 92 C{x - 3} 72 {x + 2} 56 {x} 40", 9, "#463733") + "".join(claw(x - 6 + i * 6, 30, -100, 12, 2.400, "#2b211f") + line(f"M{x - 6 + i * 6} 44 V28", 4, "#6e5a55") for i in range(3)) for x in (206, 242))}
<g transform="translate(224 142)">{shaded("body", "M-40 -54 C-20 -66 20 -66 40 -54 C56 0 50 76 24 116 H-24 C-50 76 -56 0 -40 -54Z", *FUR)}
<g id="half">{half}</g><use href="#half" transform="scale(-1 1)"/>{line("M0 -44 C4 20 4 80 0 136", 3, "#2b211f")}</g>
<g transform="translate(224 268) rotate(180) scale(.9)"><path d="M-40 34 C-30 10 30 10 40 34 C36 56 -36 56 -40 34Z" fill="#e8a23a"/>{ear("e1", -26, -22, -22, 11, 34, WING, "#8a6a60", .5)}{ear("e2", 26, -22, 22, 11, 34, WING, "#8a6a60", .5)}
{shaded("head", "M0 -36 C24 -36 38 -20 38 0 C38 14 26 20 20 32 C16 46 8 52 0 52 C-8 52 -16 46 -20 32 C-26 20 -38 14 -38 0 C-38 -20 -24 -36 0 -36Z", *FUR, '<path d="M-16 24 C-8 14 8 14 16 24 L10 54 H-10Z" fill="#8a4a20"/>')}{look(-17, -2, 7, "#8a4a1c", "#23150d")}{look(17, -2, 7, "#8a4a1c", "#23150d")}{nose(0, 38, 7, "#23150d")}</g>"""
save(__file__, ART)
