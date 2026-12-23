"""Emiliania huxleyi in its chalk hubcaps; piled up for ages they became the White Cliffs of Dover."""
from _germ import *


def disc(x, y, r, s, sq=1.0):
    rays = "".join(line(f"M{13 * cos(radians(a)):.1f} {13 * sin(radians(a)):.1f} L{25 * cos(radians(a)):.1f} {25 * sin(radians(a)):.1f}", 3, "#9cb4c0") for a in range(0, 360, 24))
    return at(x, y, r, f'<circle r="31" fill="#a8bcc6"/><circle r="28" fill="#ffffff"/>{rays}<circle r="11" fill="#d3e0e6" stroke="#9cb4c0" stroke-width="3"/>', s * sq, s)


def ehux(x, y, s):
    ring = [(66, a, .6) for a in range(0, 360, 45)] + [(46, a, .85) for a in range(22, 380, 60)] + [(0, 0, 1)]
    return at(x, y, 0, '<circle r="66" fill="#8fbf8a"/>' + "".join(disc(q * cos(radians(a)), q * sin(radians(a)), a, .98, sq) for q, a, sq in ring), s)


ART = f"""<rect width="448" height="333" fill="#bfe3f0"/><path d="M0 84 L60 60 L128 76 L196 48 L258 78 L250 196 H0Z" fill="#fbfaf3"/><path d="M0 84 L60 60 L128 76 L196 48 L258 78 L256 90 L196 60 L128 88 L60 72 L0 96Z" fill="#7fb05c"/>{line("M40 100 L46 180 M96 100 L92 186 M150 96 L158 184 M206 86 L204 180", 5, "#dcdacb")}<path d="M0 184 C100 172 320 176 448 186 V333 H0Z" fill="#3fa8b8"/><path d="M0 250 C120 236 320 242 448 254 V333 H0Z" fill="#2f8a9c"/>{ehux(302, 184, 1.28)}{ehux(100, 252, .74)}{disc(190, 296, 20, .8)}{disc(410, 306, 0, .8, .6)}{disc(414, 60, -20, .7, .7)}{disc(30, 312, 0, .5, .6)}"""
save(__file__, ART)
