"""Peregrine falcon in its stoop, wings folded back: the fastest animal alive."""
from _feather import *

SLATE = fur("#5f7082")
cloud = lambda x, y, s: at(x, y, 0, '<path d="M-60 14 C-66 -2 -48 -12 -34 -8 C-28 -28 4 -30 12 -14 C28 -24 52 -12 46 2 C60 4 60 16 50 16 H-52Z" fill="#ffffff" fill-opacity=".85"/>', s)
bars = "".join(line(f"M{x} {y} q3 7 0 14", 3, "#4a4a50") for x, y in ((-34, 12), (-20, 14), (-6, 14), (8, 14), (22, 12), (-28, 24), (-12, 26), (4, 27)))
ART = f"""{cloud(84, 268, 1)}{cloud(376, 60, 1)}{cloud(330, 296, .7)}{line("M40 34 L92 74 M84 22 L120 50 M26 90 L62 118 M176 18 L206 42", 4, "#c9d6d9")}
<g transform="translate(228 164) rotate(40) scale(1.16)">{shaded("wf", "M34 -14 C10 -48 -40 -62 -140 -46 C-110 -30 -60 -14 -10 0Z", *far(SLATE))}
{feathers(-86, 2, 172, 188, 4, 58, 13, ("#4a5866", "#6b7c8e"))}{line("M-116 -6 v12 M-130 -5 v11", 4, "#2f3944")}
{shaded("body", tube((-90, 2, 9), (-54, 2, 21), (-6, 3, 31), (40, 1, 26)), *SLATE, '<path d="M-100 8 C-40 4 20 2 90 2 V60 H-100Z" fill="#e6d3b0"/>' + bars)}
{line("M-70 16 l-18 4", 7, "#f0c22c")}{shaded("w", "M36 4 C18 -20 -30 -28 -150 -6 C-124 6 -80 16 -30 20 C4 22 34 20 36 4Z", *SLATE, line("M-130 -4 C-90 -10 -50 -6 -20 4 M-104 4 C-70 0 -40 4 -16 12 M-10 -10 q8 8 0 16 M10 -8 q8 8 0 16", 2.6, "#36424f"))}
{at(62, -2, 0, shaded("bill", "M20 -10 C34 -12 44 -2 42 12 C38 16 36 10 32 9 C26 8 20 8 16 8Z", *INKS) + '<path d="M18 -10 C24 -12 30 -9 30 -4 L20 0Z" fill="#f0c22c"/>' + shaded("head", "M-30 4 C-32 -20 -8 -30 12 -24 C28 -18 32 0 22 14 C8 26 -26 26 -30 4Z", *SNOW, '<path d="M-40 -34 H34 V-4 C26 -4 20 0 18 6 C18 14 12 20 6 16 C2 8 0 2 -8 0 C-20 0 -30 6 -40 12Z" fill="#33404d"/>') + '<circle cx="12" cy="-6" r="7.5" fill="#f0c22c"/><circle cx="12" cy="-6" r="5.4" fill="#1b1512"/><circle cx="14" cy="-8" r="1.7" fill="#fff"/>')}</g>"""
save(__file__, ART)
