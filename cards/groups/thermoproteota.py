"""Sulfolobus, lumpy and happy in a pot of hot acid ringed with yellow sulfur."""
from _germ import *

sul = lambda x, y, r, n, p, c="#a86ad0": skin(lobes(x, y, r, n, .1, 1, p), c, 6, grains(x, y, r * .7, r * .7, 12, 3, germ(c)[2]) + dna(x, y, r / 48, p * 50))
pop = lambda x, y, r: f'<path d="M{x - r} {y} A{r} {r * .9:.0f} 0 0 1 {x + r} {y}Z" fill="#c9c0a0"/><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .28:.0f}" fill="#a89c7c"/>' + shine(f"M{x - r * .55:.0f} {y - r * .3:.0f} q{r * .1:.0f} {-r * .36:.0f} {r * .4:.0f} {-r * .42:.0f}", 4, .8)
cryst = lambda x, y, s: at(x, y, 0, '<path d="M-20 0 L-12 -30 L-2 0Z M-6 0 L6 -42 L16 0Z M12 0 L24 -24 L32 0Z" fill="#f7dc3c"/><path d="M6 -42 L16 0 H8Z M-12 -30 L-2 0 H-8Z M24 -24 L32 0 H26Z" fill="#d9b01c"/>', s)
ART = f"""<rect width="448" height="333" fill="#f3ead0"/>{line("M60 60 q-16 -16 0 -32 t0 -32 M380 66 q-16 -16 0 -32 t0 -32", 8, "#ffffff")}<path d="M0 92 C120 78 320 82 448 94 V333 H0Z" fill="#d9b85c"/><path d="M26 128 C60 92 390 90 424 130 C452 170 448 343 448 343 H0 C0 343 0 166 26 128Z" fill="#b8ad8a"/>{cryst(30, 124, 1)}{cryst(100, 104, .7)}{cryst(340, 102, .8)}{cryst(410, 128, 1.05)}{pop(214, 118, 22)}{pop(284, 122, 14)}{pop(150, 126, 13)}{sul(120, 204, 52, 4, 0)}{sul(258, 192, 56, 5, 1)}{sul(376, 232, 44, 4, 2)}{sul(196, 288, 36, 3, .6)}{sul(306, 292, 32, 4, 1.6)}{sul(44, 290, 30, 4, 2.2)}"""
save(__file__, ART)
