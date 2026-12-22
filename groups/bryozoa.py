"""Sea mat on a kelp blade: rows of tiny boxes, each with one animal popping its feeding bell out of the lid."""
from _soft import *

WHT = ("#ffffff", "#ece4d3", "#b8aa8c")


def zooid(n, x, y, s, out=True):
    bell = line("M0 -14 V-46", 11, "#f3c9a0") + crown(0, -44, 9, 7, 46, "#e8875c", 5, .8, 5) if out else ""
    return at(x, y, 0, shaded(n, "M-30 0 C-34 -20 -22 -32 0 -32 C22 -32 34 -20 30 0 L30 44 C20 54 -20 54 -30 44Z", *WHT, line("M-18 12 h36 M-18 26 h36", 3, "#cfc2a4")) + f'<ellipse cy="-12" rx="17" ry="11" fill="#7a5a3c"/>' + bell + ("" if out else '<ellipse cy="-13" rx="15" ry="9" fill="#d9a878"/>'), s)


rows = "".join(zooid(f"z{j}{i}", 40 + i * 64 + j % 2 * 32, y + 8 * sin(i), s, (i * 2 + j) % 3 != 0) for j, (y, s) in enumerate(((150, .86), (206, .95), (264, 1.04))) for i in range(-1, 7))
ART = f"""{water("#8fcad3")}{ripples((40, 34), (320, 40))}<path d="M-10 140 C100 112 320 124 458 132 V343 H-10Z" fill="#8a6a2c"/><path d="M-10 140 C100 112 320 124 458 132" fill="none" stroke="#b8923c" stroke-width="7"/>{rows}<g fill="#5f9c3c">{"".join(f'<circle cx="{x}" cy="{y}" r="4"/>' for x, y in ((60, 80), (150, 56), (230, 80), (300, 66), (400, 78), (110, 100)))}</g>"""
save(__file__, ART)
