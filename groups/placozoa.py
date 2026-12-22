"""Trichoplax, thinner than paper: no front, no back, it just flows over its food and digests it."""
from _soft import *

BLOB = "M116 118 C150 66 214 86 250 74 C310 56 372 92 366 146 C362 176 392 200 364 236 C332 274 280 246 238 262 C186 280 118 274 98 230 C82 196 96 158 116 118Z"
hairs_ = "".join(f'<path d="{BLOB}" fill="none" stroke="#c98aa4" stroke-width="{w}" stroke-dasharray="2.500 7"/>' for w in (22,))
cells = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for i in range(60) for x, y, r, c in ((120 + (i * 67) % 236, 96 + (i * 43) % 156, 4 + i % 3 * 2, ("#f7c9d9", "#d98aa8", "#f0a8c0")[i % 3]),))
alga = lambda x, y, r=9: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5fa844"/><circle cx="{x - 2}" cy="{y - 3}" r="{r * .35:.1f}" fill="#a8d98c"/>'
ART = f"""{water("#dcebe6")}<circle cx="224" cy="166" r="212" fill="#eef7f3"/>{"".join(alga(x, y) for x, y in ((52, 90), (40, 210), (70, 280), (410, 70), (420, 190), (396, 290), (230, 34), (180, 306), (300, 300), (330, 40)))}
{hairs_}{shaded("body", BLOB, "#fbe0ea", "#e8a4bc", "#c0708e", cells)}<g opacity=".55">{"".join(alga(x, y, 12) for x, y in ((300, 200), (322, 176), (282, 226), (326, 214), (164, 214), (184, 236)))}</g>{shine("M130 134 C150 104 180 98 208 98", 8, .6)}"""
save(__file__, ART)
