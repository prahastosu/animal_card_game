"""Acorn worm in its U-shaped burrow, probing out with a fleshy acorn while the far end squeezes up a coil of sand."""
from _soft import *

P = [(98, 176, 13), (104, 226, 17), (150, 276, 19), (220, 284, 19), (284, 256, 20), (300, 204, 21), (300, 160, 21)]
hole = [(x, y, r + 8) for x, y, r in P]
top = "M0 156 C100 146 200 160 300 152 C360 148 410 154 448 156"
cast = "".join(f'<ellipse cx="{98 + dx}" cy="{y}" rx="{r}" ry="9" fill="#cfae74" stroke="#9a7c48" stroke-width="3"/>' for y, r, dx in ((152, 42, 0), (139, 34, 4), (126, 25, -2), (114, 15, 2)))
ART = f"""{water("#97d0d9")}{ripples((40, 40), (180, 50))}{weed(30, 70, base=162)}{weed(416, 100, base=162)}<path d="{top} V333 H0Z" fill="#cfae74"/><path d="{top} V170 C410 168 360 162 300 166 C200 174 100 160 0 172Z" fill="#ead29c"/><g fill="#b89558">{"".join(f'<ellipse cx="{(i * 83 + 20) % 448}" cy="{190 + (i * 53) % 136}" rx="8" ry="4"/>' for i in range(24))}</g>
<path d="{tube(*hole)}" fill="#7a5c34"/>{shaded("body", tube(*P), *fur("#f0b86c"), rings(P, 3, 1, "#c98a3c", 2, 38) + spots([(x + nx * 7 * k, y + ny * 7 * k, 2.6) for x, y, _, nx, ny in smooth(P)[28:38] for k in (1, -1)], "#a8642c"))}{cast}
{shaded("collar", "M274 158 C270 146 272 132 278 126 H322 C328 132 330 146 326 158 C314 166 286 166 274 158Z", *fur("#e0603c"))}{shaded("acorn", "M282 128 C272 100 280 62 304 46 C328 60 334 100 320 128 C310 134 292 134 282 128Z", *fur("#f7dcae"), shine("M292 100 C290 82 294 70 300 62", 6, .8))}{line("M340 70 q12 -6 16 -18 M346 92 q14 0 24 -8", 4, "#ffffff")}"""
save(__file__, ART)
