"""Paramecium, a furry slipper with a mouth in its side, beside blue Stentor and springy Vorticella."""
from _germ import *


def cil(P, c, L=11):
    return line(" ".join(f"M{x + k * nx * r:.0f} {y + k * ny * r:.0f} l{k * nx * L - 3:.0f} {k * ny * L + 3:.0f}" for x, y, r, nx, ny in smooth(P)[::2] for k in (1, -1)), 3, germ(c)[2])


P = [(66, 240, 20), (110, 208, 44), (170, 170, 54), (236, 126, 48), (290, 88, 30), (308, 74, 14)]
C = "#e8a04c"
vac = lambda x, y: at(x, y, 0, "".join(at(0, 0, a, '<path d="M0 0 L-4 -22 Q0 -27 4 -22Z" fill="#fff"/>') for a in range(0, 360, 45)) + '<circle r="9" fill="#fff"/>')
sten = at(376, 210, 0, line(" ".join(f"M{k * 6.4:.0f} -84 l{k:.0f} -13" for k in range(-8, 9)), 3, "#24508a") + skin("M-56 -82 C-30 -68 30 -68 56 -82 C52 -30 18 10 10 90 H-10 C-18 10 -52 -30 -56 -82Z", "#4f8fd9", 5, '<ellipse cy="-80" rx="52" ry="11" fill="#24508a"/>' + "".join(f'<circle cx="{20 - i * 5}" cy="{-50 + i * 19}" r="7" fill="#24508a"/>' for i in range(6))))
vort = lambda x, y, s: at(x, y, 0, line("M0 0 C-14 14 14 22 0 34 C-14 46 14 54 0 68 V96", 3.4, "#5f8a4c") + line("M-18 -40 l-6 -8 M-8 -42 l-2 -10 M4 -42 l1 -10 M16 -40 l6 -8", 2.6, "#5f8a4c") + skin("M-22 -38 C-14 -32 14 -32 22 -38 C24 -14 12 0 0 2 C-12 0 -24 -14 -22 -38Z", "#9ccf7c", 3) + line("M-9 -18 C-4 -8 6 -8 10 -18", 4, "#5f8a4c"), s)
ART = f"""{water("#d9ecf0", "#c3dfe6")}{cil(P, C)}{rod(P, C, 0, 1, 2.6)}<path d="M180 196 C206 186 236 158 246 132 C222 140 196 164 180 196Z" fill="#a8562c"/>{nucleus(166, 158, 21, "#8a4fa8")}<circle cx="196" cy="140" r="7" fill="#8a4fa8"/>{vac(108, 214)}{vac(262, 104)}{spots([(140, 200, 7), (214, 122, 6), (128, 182, 6)], "#8fae3c")}{sten}<path d="M0 306 C120 292 330 296 448 304 V333 H0Z" fill="#8fae94"/>{vort(222, 238, .82)}{vort(262, 250, .7)}{vort(300, 236, .84)}"""
save(__file__, ART)
