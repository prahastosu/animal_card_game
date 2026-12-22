"""Rosalia longhorn, powder blue and black, on a fallen beech."""
from _bug import *

BLU = fur("#8fb8d9")
K = "#22262e"
seg = [(12, -92), (44, -124), (78, -134), (110, -124), (134, -98), (150, -64), (156, -26), (152, 12)]
half = "".join(line(f"M{a} {b} L{c} {d}", 5, "#8fb8d9") + f'<circle cx="{c}" cy="{d}" r="6" fill="{K}"/>' for (a, b), (c, d) in zip(seg, seg[1:])) + legs([[(22, -52), (56, -76), (62, -108)], [(28, -26), (76, -26), (104, -48)], [(28, 0), (72, 40), (94, 88)]], 10, ("", "#8fb8d9", K))
ART = f"""<rect width="448" height="333" fill="#a89478"/>{line("M-10 40 C120 60 300 20 458 50 M-10 110 C100 90 260 130 458 104 M-10 190 C140 210 300 170 458 196 M-10 262 C120 246 330 284 458 256 M-10 314 C160 330 300 300 458 320", 6, "#8f7c60")}{leaf(30, 290, -20, 1.3, "#c98a4a", "#94602c")}{leaf(390, 36, 30, 1.2, "#c98a4a", "#94602c")}
{at(196, 176, 66, f'''{flip(half)}{shaded("case", "M-32 -36 C-34 20 -32 80 -14 112 C-6 118 6 118 14 112 C32 80 34 20 32 -36Z", *BLU, line("M0 -40 V118", 3, "#5f8aae") + f'<path d="M-34 14 C-20 4 -10 6 0 12 C10 6 20 4 34 14 V36 C20 30 10 34 0 38 C-10 34 -20 30 -34 36Z" fill="{K}"/><ellipse cx="-17" cy="-20" rx="9" ry="11" fill="{K}"/><ellipse cx="17" cy="-20" rx="9" ry="11" fill="{K}"/><ellipse cx="-12" cy="76" rx="8" ry="11" fill="{K}"/><ellipse cx="12" cy="76" rx="8" ry="11" fill="{K}"/>')}
{shaded("collar", "M-22 -72 H22 L30 -56 L22 -36 H-22 L-30 -56Z", *BLU, f'<ellipse cy="-58" rx="11" ry="10" fill="{K}"/>')}{shaded("head", "M-18 -70 C-20 -90 -12 -102 0 -102 C12 -102 20 -90 18 -70Z", *BLU)}{facet(-15, -86, 6, 8, "#0c0e12")}{facet(15, -86, 6, 8, "#0c0e12")}{line("M-6 -102 l-3 -9 M6 -102 l3 -9", 6, K)}''')}"""
save(__file__, ART)
