"""Field poppies and buttercups in the wind, a pepper-pot seed head between them."""
from _plant import *


def poppy(x, y, s, r=0):
    p = lambda a, c, L=70: at(0, 0, a, f'<path d="M0 6 C-30 0 -62 -30 -52 -{L - 14} C-36 -{L + 6} -18 -{L - 8} 0 -{L} C18 -{L - 8} 36 -{L + 6} 52 -{L - 14} C62 -30 30 0 0 6Z" fill="{c}" stroke="#a81c1c" stroke-width="2.500"/><path d="M0 0 C-16 -10 -16 -24 0 -32 C16 -24 16 -10 0 0Z" fill="#241418"/>')
    return at(x, y, r, p(0, "#d92c2c") + p(180, "#d92c2c") + p(90, "#f0483c") + p(-90, "#f0483c") + line(" ".join(f"M0 0 L{27 * cos(radians(a)):.0f} {27 * sin(radians(a)):.0f}" for a in range(0, 360, 20)), 3, "#241418") + '<circle r="13" fill="#8fae6c"/>' + line("M-9 0 h18 M0 -9 v18 M-6 -6 l12 12 M6 -6 l-12 12", 2.4, "#4f6a34"), s)


butter = lambda x, y, s: at(x, y, 0, petals(0, 0, 5, 40, 19, "#f7d02c", 10, edge="#d9a01c") + '<circle r="11" fill="#d9a01c"/>' + spots([(7 * cos(i * .9), 7 * sin(i * .9), 2.2) for i in range(7)], "#fff0a0"), s)
pod = at(262, 70, 6, line("M0 30 C4 120 -10 200 0 280", 6, "#8a9c6c") + '<path d="M-24 0 C-24 30 -10 38 0 38 C10 38 24 30 24 0Z" fill="#a8b88c"/><path d="M8 38 C18 34 24 24 24 0 H10 C14 14 14 26 8 38Z" fill="#869a6c"/><path d="M-32 -2 C-26 -14 26 -14 32 -2 C24 6 -24 6 -32 -2Z" fill="#8a7a4c"/>' + line("M-20 -4 h40", 3, "#c9bc8c"))
ART = f"""{outdoors("#d6ebf5", "#bcd9a4", "#8fbc5c", "#7aa84c")}{line("M130 130 C140 200 120 270 140 340 M350 160 C340 220 360 280 340 340 M64 230 C70 270 60 300 70 340 M404 256 C400 290 410 310 400 340 M228 250 C232 280 226 310 230 340", 7, "#6f9c45")}{pod}{"".join(foliage(x, 330, r, 100, 22, "#5f9440", "lance", 0, 7) for x, r in ((110, -30), (164, 20), (320, -20), (372, 26), (236, -12)))}{poppy(130, 118, 1.18, -10)}{poppy(350, 150, 1, 14)}{butter(62, 226, .95)}{butter(404, 254, .85)}{butter(228, 244, 1.05)}"""
save(__file__, ART)
