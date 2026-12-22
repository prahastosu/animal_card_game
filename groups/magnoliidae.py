"""Magnolia in full bloom on a bare twig; its beetle-proof petals predate bees."""
from _plant import *

TW = [(-10, 300), (90, 270), (190, 236), (300, 230), (460, 180)]
P_ = lambda r, L, w, c, e="#c97aa0": at(0, 0, r, f'<path d="M0 0 C{w * 1.1:.0f} {-L * .25:.0f} {w * 1.3:.0f} {-L * .75:.0f} {w * .3:.0f} {-L} C{-w * .2:.0f} {-L * 1.04:.0f} {-w * 1.2:.0f} {-L * .8:.0f} {-w * .9:.0f} {-L * .4:.0f} C{-w * .8:.0f} {-L * .2:.0f} {-w * .4:.0f} {-L * .05:.0f} 0 0Z" fill="{c}" stroke="{e}" stroke-width="2.500"/><path d="M0 0 C{w * .4:.0f} {-L * .2:.0f} {w * .5:.0f} {-L * .45:.0f} {w * .1:.0f} {-L * .7:.0f} C{-w * .3:.0f} {-L * .45:.0f} {-w * .3:.0f} {-L * .2:.0f} 0 0Z" fill="#d9709c" fill-opacity=".45"/>')
bloom = "".join(P_(r, 146, 38, "#f3bcd2") for r in (-88, 88, -52, 52, -18, 18)) + '<path d="M-16 -8 C-18 -40 -8 -64 0 -68 C8 -64 18 -40 16 -8Z" fill="#a8bf5c"/>' + line("M-20 -10 l-12 -22 M-10 -8 l-6 -30 M20 -10 l12 -22 M10 -8 l6 -30", 6, "#e0506a") + "".join(P_(r, 104, 40, "#fbe0ea") for r in (-62, 62, 0))
bud = lambda x, y, r, s: at(x, y, r, '<path d="M0 0 C-26 -20 -26 -56 0 -92 C26 -56 26 -20 0 0Z" fill="#e08ab0"/><path d="M0 0 C-8 -26 -4 -60 0 -92 C26 -56 26 -20 0 0Z" fill="#c9608f"/><path d="M-16 2 C-18 -18 18 -18 16 2Z" fill="#7a6a4c"/>', s)
ART = f"""{close("#cfe3f0", "#e6f1f8")}{stalk(TW, 15, "#6f5642")}{line("M110 262 C120 220 96 180 100 150 M350 218 C360 180 384 160 384 130", 10, "#6f5642")}{bud(100, 152, -10, 1)}{bud(384, 132, 12, .9)}{at(224, 230, 0, bloom, 1.18)}<path d="M200 236 C204 218 246 218 250 236Z" fill="#7a6a4c"/>{at(300, 304, 74, P_(0, 74, 22, "#fbe0ea"))}"""
save(__file__, ART)
