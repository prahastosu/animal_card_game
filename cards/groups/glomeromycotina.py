"""Arbuscular mycorrhiza: fungal threads grow tiny trees inside root cells, trading soil minerals for sugar."""
from _germ import *


def tree(x, y, r, L, d, w):
    if d == 0:
        return ""
    X, Y = x + L * sin(radians(r)), y - L * cos(radians(r))
    return line(f"M{x:.0f} {y:.0f} L{X:.0f} {Y:.0f}", w, "#e8a02c") + "".join(tree(X, Y, r + k, L * .74, d - 1, max(w * .74, 2.4)) for k in (-32, 30))


cell = lambda x, y, w, h, c: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{c}" stroke="#7f9c5c" stroke-width="5"/>'
root = "".join(cell(x, y, 88, 74, ("#e3edc4", "#d6e4b0")[(i + j) % 2]) for j, y in enumerate((106, 182)) for i, x in enumerate(range(-30 - j * 40, 450, 90)))
ves = lambda x, y, r: at(x, y, r, '<ellipse rx="15" ry="21" fill="#f7c95c" stroke="#b8741c" stroke-width="4"/>')
sp = lambda x, y, r: ball_germ(x, y, r, "#f0b84c", 0, 6)
ART = f"""<rect width="448" height="333" fill="#6f5240"/><g fill="#5a4132">{"".join(f'<ellipse cx="{(i * 97 + 12) % 448}" cy="{(i * 53 + 20) % 333}" rx="{12 + i % 3 * 5}" ry="8"/>' for i in range(22))}</g><rect x="-10" y="92" width="470" height="178" fill="#9cb86c"/>{root}{line("M60 40 C80 70 96 80 102 100 V260 M102 180 H190 M190 180 H376 M376 180 V280 C380 300 400 310 420 316 M102 260 C100 290 70 300 40 312 M60 40 C40 30 20 34 -10 24 M60 40 C90 20 130 30 160 24 M376 280 C350 300 320 300 300 316", 6, "#e8a02c")}{tree(194, 178, 0, 21, 5, 6)}{tree(284, 178, 0, 21, 5, 6)}{tree(154, 254, 0, 21, 5, 6)}{tree(244, 254, 0, 21, 5, 6)}{tree(334, 254, 0, 21, 5, 6)}{line("M154 254 V262 M244 254 V262 M334 254 V262", 6, "#e8a02c")}{ves(56, 146, 20)}{ves(420, 146, -20)}{ves(54, 222, 0)}{sp(168, 28, 19)}{sp(36, 312, 17)}{sp(300, 314, 17)}{sp(424, 314, 15)}{sp(230, 50, 12)}{at(372, 50, 0, '<path d="M-30 0 L-14 -22 L16 -20 L30 2 L10 20 L-18 18Z" fill="#8f9ca8"/><path d="M-14 -22 L16 -20 L6 0 L-12 -2Z" fill="#b8c4cf"/>')}"""
save(__file__, ART)
