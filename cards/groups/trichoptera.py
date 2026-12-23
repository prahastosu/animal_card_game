"""Caddisfly larva dragging the stone sleeping bag it glued together with silk."""
from _bug import *

TAN = fur("#c9a45c")
P = [(80, 236, 25), (150, 226, 34), (220, 212, 39), (272, 200, 38)]
tones = ("#c98a5c", "#8f9aa4", "#d9c08c", "#a8705c", "#7a8a7f", "#b8b0a4", "#8a6a4c")
stones = "".join(f'<ellipse cx="{x + nx * r * o + (i % 3) * 2:.0f}" cy="{y + ny * r * o:.0f}" rx="{11 + (i * 5 + k) % 4}" ry="{9 + (i + k * 2) % 3}" fill="{tones[(i * 3 + k * 2) % 7]}" stroke="#5f5140" stroke-width="2.500" transform="rotate({(i * 37 + k * 50) % 90} {x + nx * r * o:.0f} {y + ny * r * o:.0f})"/>' for k, o in enumerate((.86, .4, -.06, -.5, -.9)) for i, (x, y, r, nx, ny) in enumerate(smooth(P)[k % 2:31:3]))
ART = f"""<rect width="448" height="333" fill="#b4dce0"/>{ripples((40, 50), (300, 70))}{bed("#d9c48c", "#a88f5c")}<g>{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="{c}"/>' for x, y, r, c in ((30, 304, 22, "#8f9aa4"), (92, 316, 16, "#c98a5c"), (400, 306, 26, "#a8705c"), (350, 320, 16, "#8f9aa4"), (200, 318, 18, "#b8b0a4"), (268, 312, 13, "#7a8a7f")))}</g>{weed(416, 190)}{weed(436, 120, "#8fb85c")}
{legs([[(318, 196), (346, 226), (340, 268)], [(334, 192), (376, 214), (384, 258)]], 8, far(TAN))}{shaded("body", tube((270, 200, 22), (310, 190, 20), (344, 176, 16)), *TAN, line("M300 166 q8 22 4 48 M324 162 q8 22 4 44", 5, "#5f4420"))}
{shaded("case", tube(*P), *fur("#6f604c"), stones)}{legs([[(308, 206), (326, 244), (312, 286)], [(324, 202), (356, 236), (362, 278)], [(338, 192), (374, 194), (402, 224)]], 9, TAN)}{oval("head", 354, 168, 22, 18, fur("#8a5f2c"), rot=-20)}{facet(362, 160, 5, 6, "#17110d")}{line("M372 172 l10 4 M368 180 l6 8", 5, "#5f4420")}"""
save(__file__, ART)
