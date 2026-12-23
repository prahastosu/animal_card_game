"""Green sulfur bacteria at the dim bottom of a lake, spitting out yellow sulfur as plants spit out oxygen."""
from _germ import *


def cb(x, y, r, s=1):
    return at(x, y, r, rod([(-32, 0, 29), (32, 0, 29)], "#4f9c4c", 0, 0, inside="".join(f'<ellipse cx="{a}" cy="{k * 16}" rx="9" ry="4.500" fill="#2f6f3a"/>' for a in range(-36, 40, 18) for k in (1, -1)) + dna(0, 0, .6, 0, "#e6f7c9")) + "".join(f'<circle cx="{a}" cy="{b}" r="{q}" fill="#f7d93c" stroke="#d9a81c" stroke-width="2"/>' for a, b, q in ((-46, -28, 9), (-20, -38, 7), (50, -26, 8), (16, 37, 9), (60, 18, 6))), s)


beam = '<path d="M150 0 H298 L400 333 H48Z" fill="#fff" fill-opacity=".10"/><path d="M190 0 H258 L300 333 H148Z" fill="#fff" fill-opacity=".10"/>'
ART = f"""<rect width="448" height="333" fill="#1f4f56"/><rect width="448" height="96" fill="#3f8088"/><path d="M0 96 C120 84 320 88 448 98 V200 H0Z" fill="#2f666e"/><path d="M0 262 C120 250 320 254 448 266 V333 H0Z" fill="#17363c"/>{beam}{cb(126, 128, -16, 1.05)}{cb(300, 110, 22, 1)}{cb(218, 216, 4, 1.15)}{cb(368, 232, -30, .85)}{cb(72, 246, 30, .85)}{"".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#f7d93c"/>' for x, y in ((40, 300), (130, 312), (190, 298), (260, 314), (330, 304), (410, 312), (30, 160), (420, 150)))}"""
save(__file__, ART)
