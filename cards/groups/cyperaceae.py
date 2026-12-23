"""Papyrus fireworks on the Nile, the sedge that gave paper its name."""
from _plant import *


def pap(x, y, s, c):
    rays = "".join(line(f"M0 0 Q{70 * sin(radians(a)):.0f} {-86 * cos(radians(a)):.0f} {104 * sin(radians(a * 1.12)):.0f} {-88 * cos(radians(a * 1.12)):.0f}", 3.6, c if i % 2 else mix(c, "#ffffff", .22)) + f'<ellipse cx="{104 * sin(radians(a * 1.12)):.0f}" cy="{-88 * cos(radians(a * 1.12)):.0f}" rx="4" ry="6" fill="#b88a3c"/>' for i, a in enumerate(range(-112, 113, 11)))
    return line(f"M{x} {y} L{x + 2} 330", 8 * s, "#7fa84c") + at(x, y, 0, rays + "".join(foliage(0, 0, a, 46, 11, "#5f8f3c", "lance", 0) for a in (-80, 80, -40, 40)), s)


ART = f"""<rect width="448" height="333" fill="#fbe6c4"/><circle cx="356" cy="92" r="34" fill="#f7c46c"/><path d="M0 214 L60 150 L120 214Z" fill="#e8c492"/><path d="M60 150 L78 214 H120Z" fill="#d9ae78"/><path d="M80 214 L124 168 L170 214Z" fill="#e8c492"/><path d="M0 212 H448 V333 H0Z" fill="#7fb8c4"/><path d="M0 212 H448 V222 H0Z" fill="#b8cc7c"/>{line("M30 246 h60 M300 240 h70 M210 262 h40 M380 280 h50", 4, "#b9dce0")}{pap(80, 150, .74, "#6f9c45")}{pap(384, 164, .76, "#6f9c45")}{pap(300, 116, .9, "#5f9440")}{pap(160, 108, .98, "#5f9440")}{pap(228, 150, .84, "#7fae54")}<path d="M-10 316 C120 300 330 304 458 316 V343 H-10Z" fill="#7a8f45"/>{at(332, 288, 0, '<path d="M-26 6 C-30 -10 -8 -16 6 -12 C14 -14 22 -8 24 4 C10 12 -14 12 -26 6Z" fill="#f7f3ea"/>' + line("M18 -8 C26 -18 18 -30 24 -40", 6, "#f7f3ea") + '<path d="M22 -46 L42 -40 L24 -36Z" fill="#e8a03c"/><circle cx="25" cy="-42" r="1.800" fill="#17110d"/>')}"""
save(__file__, ART)
