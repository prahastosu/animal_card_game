"""Peanut worm in its burrow, sweeping the seabed with a frilly mouth it can swallow whole."""
from _soft import *

TAN = fur("#c98a5c")
P = [(98, 292, 14), (140, 286, 36), (206, 268, 42), (258, 232, 34), (276, 186, 17), (276, 142, 13), (262, 104, 14)]
top = "M0 158 C100 146 200 160 300 152 C360 148 410 154 448 156"
ART = f"""{water("#9ad4dc")}{ripples((40, 40), (340, 46))}{weed(60, 90, base=164)}{weed(400, 110, base=164)}<path d="{top} V333 H0Z" fill="#d9bc84"/><path d="{top} V172 C410 168 360 162 300 168 C200 176 100 162 0 174Z" fill="#f0dcaa"/><g fill="#c0a068">{"".join(f'<ellipse cx="{(i * 83 + 20) % 448}" cy="{190 + (i * 37) % 136}" rx="8" ry="4"/>' for i in range(22))}</g>
<path d="{tube(*[(x, y, r + 8) for x, y, r in P[:6]])}" fill="#8a6a44"/>{shaded("body", tube(*P), *TAN, rings(P, 3, 1, "#a8683c", 4, 40) + line(" ".join("M" + " L".join(f"{x + nx * r * k:.0f} {y + ny * r * k:.0f}" for x, y, r, nx, ny in smooth(P)[4:42]) for k in (-.5, 0, .5)), 2.4, "#a8683c"))}
{at(258, 98, -16, "".join(at(0, 0, a, '<path d="M0 0 C16 -14 30 -12 46 -22 L42 -8 L56 -4 L44 4 L50 16 L36 10 C24 12 12 8 0 0Z" fill="#f7c9a0"/>') for a in (190, 226, 262, 298, 334, 10)) + '<circle r="13" fill="#e8a074"/><circle r="5" fill="#8a4a2c"/>')}{at(150, 146, 0, '<path d="M-20 8 C-18 -12 18 -12 20 8Z" fill="#f7efe0"/>' + line("M-11 4 L-6 -5 M0 4 V-7 M11 4 L6 -5", 2, "#c0a88c"))}"""
save(__file__, ART)
