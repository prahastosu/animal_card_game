"""Tusk shell buried head-down, feeling through the sand for prey smaller than a pinhead."""
from _soft import *

IV = ("#ffffff", "#f3e8d0", "#c0a87c")
P = [(330, 62, 7), (300, 118, 14), (256, 176, 22), (200, 226, 30)]
top = "M0 112 C100 100 200 114 300 106 C360 102 410 108 448 110"
grain = "".join(f'<ellipse cx="{(i * 83 + 20) % 448}" cy="{146 + (i * 53) % 180}" rx="8" ry="4"/>' for i in range(28))
threads = line("M176 250 C140 230 110 240 78 222 M174 258 C130 262 100 252 54 268 M178 266 C150 290 120 280 88 308 M190 270 C180 300 190 310 176 330 M206 268 C222 290 236 292 250 312 M212 258 C240 266 262 260 290 276", 3.4, "#f0a08c")
bulbs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#e0785c"/>' for x, y in ((76, 221), (52, 268), (86, 309), (250, 313), (292, 277)))
foram = lambda x, y: at(x, y, 0, '<circle r="8" fill="#fff"/><circle cx="9" cy="-6" r="6" fill="#fff"/><circle cx="14" cy="3" r="4" fill="#fff"/><path d="M-8 0 a8 8 0 0 1 8 -8" stroke="#b8a07c" stroke-width="2" fill="none"/>')
ART = f"""{water("#9fd6e0")}{ripples((50, 40), (180, 50))}{weed(410, 80, base=116)}<path d="{top} V333 H0Z" fill="#cfae74"/><path d="{top} V126 C410 122 360 116 300 122 C200 130 100 114 0 128Z" fill="#ead29c"/><g fill="#b89558">{grain}</g>{foram(66, 200)}{foram(44, 246)}{foram(70, 322)}{foram(300, 292)}{foram(256, 330)}{foram(370, 240)}
{threads}{bulbs}{shaded("foot", "M176 236 C150 260 140 290 158 306 C176 300 190 290 200 276 C212 280 224 270 222 254Z", *fur("#f0b49c"))}{shaded("shell", tube(*P), *IV, line(" ".join("M" + " L".join(f"{x + nx * r * k:.0f} {y + ny * r * k:.0f}" for x, y, r, nx, ny in smooth(P)) for k in (-.6, -.2, .2, .6)), 3, "#cdb88c") + rings(P, 7, 1, "#cdb88c", 5, 30))}<ellipse cx="190" cy="236" rx="31" ry="11" fill="#a8845c" transform="rotate(42 190 236)"/>{line("M338 44 q6 -12 0 -22 M326 42 q-4 -12 -14 -16", 4, "#ffffff")}"""
save(__file__, ART)
