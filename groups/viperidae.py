"""Rattlesnake ready to strike: coiled body, S-shaped neck, wide triangular head with fangs, raised rattle."""
from _reptile import *

SKIN = ("#d9bd8c", "#b6935c", "#7d6238")


def diamonds(p, a=2, b=None, step=8):
    out = ""
    for x, y, r, nx, ny in smooth(p)[a:b:step]:
        out += at(round(x + nx * r * .25, 1), round(y + ny * r * .25, 1), round(degrees(atan2(nx, -ny)), 1), f'<path d="M{-r * .95:.1f} 0 L0 {-r * .8:.1f} L{r * .95:.1f} 0 L0 {r * .7:.1f}Z" fill="#5a3d22" stroke="#f3e3bd" stroke-width="2.500"/><path d="M{-r * .4:.1f} 0 L0 {-r * .32:.1f} L{r * .4:.1f} 0 L0 {r * .3:.1f}Z" fill="#9a7444"/>')
    return out


C1 = [(70, 250, 17), (104, 272, 23), (170, 280, 25), (240, 278, 25), (300, 266, 22), (326, 240, 18)]
C2 = [(96, 224, 17), (132, 240, 22), (190, 246, 23), (250, 240, 21), (290, 222, 17)]
C3 = [(124, 200, 16), (160, 212, 20), (212, 212, 19), (252, 196, 16)]
NECK = [(214, 200, 18), (180, 172, 17), (176, 134, 16), (206, 112, 15), (246, 118, 13), (274, 112, 12)]
TAIL = [(330, 252, 14), (358, 232, 11), (372, 200, 8), (376, 172, 6)]
rattle = "".join(f'<path d="M{-9 + i * .9} {-i * 9} q{9 - i * .9} -7 {18 - i * 1.8} 0 l-2 8 h-{14 - i * 1.8}Z" fill="{("#d8c79a", "#b39f6c")[i % 2]}"/>' for i in range(6))
HEAD = "M-22 -22 C-4 -32 14 -28 30 -20 C52 -14 70 -6 74 4 L70 12 C48 8 26 8 6 14 C-8 22 -26 22 -32 12 C-36 -2 -32 -14 -22 -22Z"
JAW = "M-12 8 C12 8 38 14 62 24 C62 32 50 34 36 32 C16 28 -4 26 -16 18Z"
ART = f"""{ground(**SAND)}
{shaded("tail", tube(*TAIL), *SKIN, rings(TAIL, 7, 3, "#3b2a1a", 4))}{at(376, 164, 8, rattle, 1.1)}{line("M394 130 q8 -8 6 -18 M404 140 q14 -12 12 -30 M356 132 q-9 -7 -8 -18", 3, "#c0935a")}
{shaded("c3", tube(*C3), *SKIN, diamonds(C3, 4))}{shaded("c2", tube(*C2), *SKIN, diamonds(C2, 3))}{shaded("c1", tube(*C1), *SKIN, diamonds(C1, 3) + stripe(C1, -.85, 5, "#f3e3bd"))}
{shaded("neck", tube(*NECK), *SKIN, diamonds(NECK, 6))}
{at(278, 106, -6, '<path d="M0 6 L66 8 L58 26 L4 22Z" fill="#e29a94"/>' + forked(50, 20, 8) + shaded("jaw", JAW, *SKIN) + '<path d="M56 6 q8 12 2 24 q-9 -10 -8 -23Z M46 6 q7 10 2 20 q-8 -8 -8 -19Z" fill="#fffaf0" stroke="#b9a27a" stroke-width="1"/>' + shaded("head", HEAD, *SKIN, '<path d="M24 -8 L-30 12 L-34 0 L20 -20Z" fill="#5a3d22"/>') + look(32, -9, 5, "#e8b83c", "#3b2a1a", True) + line("M20 -18 L44 -10", 4, "#7d6238") + '<ellipse cx="52" cy="-1" rx="3" ry="2.400" fill="#3b2a1a"/><circle cx="66" cy="0" r="1.600" fill="#3b2a1a"/>', 1.1)}"""
save(__file__, ART)
