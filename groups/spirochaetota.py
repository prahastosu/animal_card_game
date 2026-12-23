"""Borrelia, the Lyme disease spirochete, winding out of a tick between red blood cells."""
from _germ import *

spiral = lambda x0, y0, a, L, w, c, amp=13: at(x0, y0, a, line("M" + " L".join(f"{d} {amp * min(1, d / 30, (L - d) / 30 + .1) * sin(d / 7.6):.1f}" for d in range(0, L, 2)), w + 5, germ(c)[2]) + line("M" + " L".join(f"{d} {amp * min(1, d / 30, (L - d) / 30 + .1) * sin(d / 7.6):.1f}" for d in range(0, L, 2)), w, germ(c)[0]))
rbc = lambda x, y, r, rot=0: at(x, y, rot, f'<ellipse rx="{r}" ry="{r * .8:.0f}" fill="#b8283a"/><ellipse cy="-4" rx="{r}" ry="{r * .78:.0f}" fill="#e0485a"/><ellipse cy="-3" rx="{r * .5:.0f}" ry="{r * .34:.0f}" fill="#c43a4c"/>')
tick = at(366, 74, -36, line("M-24 -26 C-50 -44 -60 -40 -74 -30 M-30 -8 C-56 -16 -68 -8 -78 6 M-30 10 C-54 10 -62 24 -66 36 M-20 26 C-38 36 -40 48 -40 58 M24 -26 C50 -44 60 -40 74 -30 M30 -8 C56 -16 68 -8 78 6 M30 10 C54 10 62 24 66 36 M20 26 C38 36 40 48 40 58", 7, "#4f2c1c") + '<path d="M-10 -40 L-6 -58 H6 L10 -40Z" fill="#4f2c1c"/>' + shaded("tick", "M0 -46 C26 -44 38 -16 38 10 C38 40 20 54 0 54 C-20 54 -38 40 -38 10 C-38 -16 -26 -44 0 -46Z", *fur("#a8542c")) + '<path d="M0 -46 C18 -44 28 -28 28 -14 C12 -4 -12 -4 -28 -14 C-28 -28 -18 -44 0 -46Z" fill="#4f2c1c"/>')
ART = f"""<rect width="448" height="333" fill="#fbd9d0"/>{rbc(66, 70, 46, 12)}{rbc(180, 126, 42, -20)}{rbc(396, 232, 50, 24)}{rbc(84, 268, 50, -10)}{rbc(262, 290, 44, 14)}{tick}{spiral(300, 116, 154, 330, 7, "#6f5fc0")}{spiral(330, 180, 158, 240, 7, "#4f86c0")}{spiral(220, 30, 164, 150, 6, "#6f5fc0", 11)}"""
save(__file__, ART)
