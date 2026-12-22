"""Saguaro crowned with white flowers, an elf owl at home in its side, prickly pear below."""
from _plant import *

GR = fur("#5f9c62")


def ribs(P):
    s = smooth(P)
    return line(" ".join("M" + " L".join(f"{x + nx * r * k:.0f} {y + ny * r * k:.0f}" for x, y, r, nx, ny in s) for k in (-.6, -.2, .2, .6)), 4, "#3f7a48") + line(" ".join(f"M{x + nx * r * k:.0f} {y + ny * r * k:.0f} l{4 * (1 if k > 0 else -1)} -5" for x, y, r, nx, ny in s[1::2] for k in (-.4, 0, .4)), 2.2, "#f7efcf")


M = [(224, 320, 38), (224, 200, 40), (224, 100, 36), (224, 66, 28)]
A = [(224, 214, 18), (150, 218, 22), (124, 190, 22), (122, 120, 20), (122, 106, 17)]
B = [(224, 180, 18), (300, 184, 21), (326, 156, 21), (328, 96, 19), (328, 84, 16)]
fl = lambda x, y, r=0, s=1: at(x, y, r, petals(0, 0, 8, 19, 7, "#fffaf0", 0, edge="#d9cfa8") + '<circle r="7" fill="#f7d03c"/>', s)
pad = lambda n, x, y, r, s: at(x, y, r, shaded(n, "M0 0 C-30 -8 -38 -50 -22 -76 C-8 -90 14 -88 26 -72 C38 -46 28 -8 0 0Z", *fur("#7fb06c"), line(" ".join(f"M{a} {b} l3 -6 M{a} {b} l-4 -5" for a, b in ((-14, -20), (10, -22), (-20, -44), (2, -44), (20, -48), (-10, -66), (12, -68))), 2.4, "#f7efcf")), s)
pear = lambda x, y, r: at(x, y, r, '<path d="M-8 0 C-12 -14 -9 -24 0 -26 C9 -24 12 -14 8 0Z" fill="#d9306a"/>')
ART = f"""<rect width="448" height="333" fill="#fbd9b4"/><circle cx="60" cy="70" r="30" fill="#fff0cc"/><path d="M0 236 L50 190 H120 L150 230 L300 236 L340 176 H400 L448 220 V333 H0Z" fill="#e8a47c"/><path d="M0 284 C120 272 320 278 448 286 V333 H0Z" fill="#d9a86c"/>{shaded("a", tube(*A), *GR, ribs(A))}{shaded("b", tube(*B), *GR, ribs(B))}{shaded("m", tube(*M), *GR, ribs(M))}{fl(206, 44, -14)}{fl(228, 36)}{fl(248, 46, 14)}{fl(122, 88, 0, .9)}{fl(328, 66, 0, .9)}
<ellipse cx="224" cy="138" rx="19" ry="23" fill="#3a2a1c"/>{at(224, 142, 0, '<path d="M-14 16 C-17 -8 -12 -17 0 -17 C12 -17 17 -8 14 16Z" fill="#a8845c"/><circle cx="-6" cy="-5" r="6" fill="#f7d03c"/><circle cx="6" cy="-5" r="6" fill="#f7d03c"/><circle cx="-6" cy="-5" r="3" fill="#17110d"/><circle cx="6" cy="-5" r="3" fill="#17110d"/><path d="M-3 1 L0 8 L3 1Z" fill="#e8d9a8"/>')}
{pad("p1", 378, 316, -8, 1.05)}{pad("p2", 392, 240, 24, .8)}{pad("p3", 366, 236, -26, .74)}{pear(410, 176, 24)}{pear(340, 184, -26)}{pear(424, 184, 40)}{pad("p4", 60, 318, 6, .9)}{pear(64, 240, 6)}{pear(46, 246, -16)}"""
save(__file__, ART)
