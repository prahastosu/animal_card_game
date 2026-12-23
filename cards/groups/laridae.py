"""Herring gull giving its long call from a harbour post, bill wide open."""
from _feather import *

SILVER = fur("#a9b4be")
BODY = [(116, 184, 12), (152, 172, 31), (204, 156, 39), (242, 132, 30), (264, 98, 21)]
ART = f"""{swell(256, "#9fd0d8")}{line("M20 286 h60 M330 284 h70 M280 312 h60", 3, "#d3ecef")}{shaded("post", "M150 246 C170 238 220 238 240 246 V350 H150Z", "#b89a78", "#8f7252", "#634c34", line("M172 262 v60 M196 256 v40 M216 266 v60", 3, "#6b5238"))}<ellipse cx="195" cy="246" rx="45" ry="9" fill="#d9bd98"/>
{shank("lf", (208, 184), (222, 212), (216, 242), 12, far(SNOW), "#d98a90", 1.150)}
{feathers(124, 180, 164, 190, 5, 54, 15, ("#f7f4ee", "#ddd6ca"))}
{shaded("body", tube(*BODY), *SNOW)}
{shank("l", (184, 188), (198, 216), (190, 245), 14, SNOW, "#e8a0a4", 1.150)}
{folded("w", 230, 150, -6, 152, 58, SILVER, INKS, 5, 2, '')}<g fill="#f7f4ee"><circle cx="104" cy="164" r="3.500"/><circle cx="112" cy="174" r="3.500"/><circle cx="122" cy="182" r="3"/></g>
{at(274, 78, -34, bill("b", 20, 2, 0, 48, 16, fur("#f0c23c"), .3, gape=30) + '<circle cx="50" cy="26" r="0"/>' + shaded("head", "M-26 4 C-28 -20 -6 -30 12 -24 C28 -18 32 -2 24 10 C12 22 -22 24 -26 4Z", *SNOW) + look(10, -8, 5.500, "#f0dc7a", "#c9742c"))}
<g fill="none" stroke="#7fa8b4" stroke-width="4" stroke-linecap="round"><path d="M346 34 q10 14 4 30 M364 22 q16 22 8 48 M382 10 q22 32 12 68"/></g>"""
save(__file__, ART)
