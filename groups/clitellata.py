"""Earthworm dragging a fallen leaf down its burrow, turning litter into soil."""
from _soft import *

PINK = fur("#d9807c")
P = [(30, 308, 9), (100, 296, 15), (168, 262, 17), (232, 266, 18), (286, 234, 18), (290, 168, 17), (300, 112, 15), (330, 88, 9)]
Q = [(x, y, r + 7) for x, y, r in P[:6]]
soil_top = "M0 142 C90 130 180 142 260 136 C330 132 390 138 448 140"
ART = f"""<path d="{soil_top} V333 H0Z" fill="#6f4e36"/><path d="{soil_top} V158 C390 154 330 148 260 152 C180 158 90 146 0 158Z" fill="#5f8a3c"/><g fill="#5a3d28">{"".join(f'<ellipse cx="{(i * 83 + 20) % 448}" cy="{176 + (i * 37) % 150}" rx="9" ry="5"/>' for i in range(24))}</g><g fill="#a8937c">{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}"/>' for x, y, r in ((390, 290, 20), (60, 220, 14), (416, 220, 11), (340, 318, 13)))}</g>
{shaded("carrot", "M96 150 C120 142 146 148 150 160 C146 190 130 226 122 244 C112 222 96 186 92 162Z", *fur("#f0862c"), line("M96 176 h16 M136 184 h-14 M106 206 h12", 3, "#b85c14"))}{line("M120 148 C112 110 96 90 80 74 M122 148 C122 108 124 84 122 58 M126 148 C136 112 150 96 166 86", 6, "#5f9c45")}{line("M88 90 l-14 2 M100 110 l-16 0 M122 80 l-12 -10 M123 94 l13 -10 M146 104 l14 4", 5, "#5f9c45")}
<path d="{tube(*Q)}" fill="#3f2a1c"/><path d="M262 150 C270 130 316 130 322 150Z" fill="#3f2a1c"/>{leaf(326, 90, -24, 1.7, "#d9863c", "#9a5420")}{shaded("body", tube(*P), *PINK, line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} L{x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in smooth(P)[4:68:2]), 2, "#b85f5f") + rings(P, 100, 7, "#f0a08c", 42, 60))}
"""
save(__file__, ART)
