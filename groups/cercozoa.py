"""Paulinella in its little brick vase, and Chlorarachnion joined up in a green spider's web."""
from _germ import *

bricks = "".join(f'<path d="M{-w + 5} {y} Q0 {y + 12} {w - 5} {y}" fill="none" stroke="#a8743c" stroke-width="3.500"/>' + line(" ".join(f"M{x} {y + 9 - abs(x) * .14:.0f} v15" for x in range(-w + 14 + (i % 2) * 10, w - 8, 21)), 3, "#a8743c") for i, (y, w) in enumerate(((-76, 34), (-54, 52), (-32, 62), (-10, 67), (12, 66), (34, 60), (56, 48))))
paul = at(120, 172, -8, line("M-8 -96 C-20 -120 -44 -118 -60 -138 M0 -98 C-2 -124 10 -134 6 -152 M8 -96 C24 -116 44 -112 58 -128 M-22 -122 L-26 -142 M26 -110 L30 -130", 5, "#8fb8a0") + shaded("vase", "M-20 -98 H20 C22 -84 70 -50 68 -4 C66 46 30 88 0 92 C-30 88 -66 46 -68 -4 C-70 -50 -22 -84 -20 -98Z", *fur("#e6c08c"), bricks) + line("M-34 -20 C-40 20 -10 40 -4 10 C0 -14 26 -30 34 -4 C40 20 30 50 10 56", 15, "#2f8f7a") + line("M-34 -20 C-40 20 -10 40 -4 10 C0 -14 26 -30 34 -4 C40 20 30 50 10 56", 7, "#5fc4a8"))
N = [(284, 92), (380, 74), (330, 166), (420, 176), (264, 236), (372, 262)]
web = line("M284 92 L380 74 M284 92 L330 166 M380 74 L330 166 M380 74 L420 176 M330 166 L420 176 M330 166 L264 236 M330 166 L372 262 M420 176 L372 262 M264 236 L372 262 M284 92 L240 60 M284 92 L236 130 M380 74 L400 24 M420 176 L456 150 M264 236 L236 290 M372 262 L390 310 M372 262 L430 290 M264 236 L220 226", 5, "#7fae5c")
chl = "".join(at(x, y, i * 40, skin(lobes(0, 0, 30, 4, .1, 1, i), "#9ccf7c", 4) + "".join(at(0, 0, a, '<ellipse cy="-17" rx="7" ry="10" fill="#2f8a3f"/>') for a in (0, 90, 180, 270)) + '<circle r="7" fill="#7a4fa8"/>') for i, (x, y) in enumerate(N))
ART = f"""{close("#dfeae8", "#eff5f4")}{web}{chl}{paul}"""
save(__file__, ART)
