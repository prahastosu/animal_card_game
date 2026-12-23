"""Haloquadratum: flat square cells that tile together like stamps, turning salt lakes pink."""
from _germ import *


def tile(x, y, r, s, c):
    gas = "".join(f'<ellipse cx="{a}" cy="{b}" rx="4.500" ry="7" fill="#fff" fill-opacity=".85"/>' for k in range(9) for a, b in (((-34 + k * 8.5), -34 if k % 2 else 34), (-34 if k % 2 else 34, (-34 + k * 8.5))))
    return at(x, y, r, skin("M-44 -44 H44 V44 H-44Z", c, 5, gas + dna(0, 0, .62)), s)


salt = lambda x, y, s, r: at(x, y, r, '<path d="M-20 -8 L0 -18 L20 -8 L0 2Z" fill="#ffffff"/><path d="M-20 -8 L0 2 V24 L-20 14Z" fill="#e6eaf2"/><path d="M20 -8 L0 2 V24 L20 14Z" fill="#c3cbdc"/>', s)
A, B = "#e8688c", "#f08a7c"
ART = f"""<rect width="448" height="333" fill="#fbc9d3"/><path d="M0 230 C120 214 320 220 448 236 V333 H0Z" fill="#f7b0c0"/>{at(196, 140, -10, "".join(tile(a, b, 0, .95, c) for a, b, c in ((-96, -48, A), (0, -48, B), (96, -48, A), (-48 - 48, 48, B), (0, 48, A), (96, 48, B))))}{tile(374, 74, 24, .62, A)}{tile(386, 216, -18, .7, B)}{tile(60, 280, 14, .56, A)}{salt(150, 296, 1.2, 0)}{salt(196, 306, .9, 0)}{salt(290, 296, 1.4, 0)}{salt(340, 310, .9, 0)}{salt(420, 296, 1.1, 0)}{salt(20, 220, .8, 0)}"""
save(__file__, ART)
