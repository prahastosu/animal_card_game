"""Blind snake underground among ant eggs: shiny as a worm, blunt at both ends, eyes only dark dots."""
from _reptile import *

SKIN = ("#d39a8e", "#a9685f", "#74423e")
BODY_ = [(60, 236, 10), (96, 264, 12), (142, 262, 12), (170, 226, 12), (206, 196, 12), (252, 206, 12), (276, 244, 12), (318, 262, 12), (354, 238, 12), (360, 200, 12)]
tunnel = tube(*[(x, y, 23) for x, y, r in [(20, 206, 0)] + BODY_ + [(352, 164, 0), (336, 146, 0)]])
eggs = "".join(at(x, y, a, '<ellipse rx="9" ry="6" fill="#fbf6e8"/><path d="M-8 2 Q0 8 8 2 Q0 5 -8 2Z" fill="#d8ccb0"/>') for x, y, a in ((318, 150, 20), (334, 140, -30), (322, 130, 60), (338, 156, 0), (326, 164, -20), (312, 138, 80)))
stones = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="#8f6a45"/>' for x, y, r in ((60, 150, 12), (120, 180, 8), (230, 140, 14), (420, 190, 13), (230, 296, 12), (400, 300, 10), (30, 300, 9), (170, 310, 7), (130, 130, 6)))
ART = f"""<path d="M0 92 C110 82 240 98 330 88 C380 84 420 90 448 90 V333 H0Z" fill="#7a5334"/><path d="M0 92 C110 82 240 98 330 88 C380 84 420 90 448 90 V102 C380 96 300 104 220 106 C140 106 60 96 0 106Z" fill="#6f9c45"/>
<g fill="#5a8a38">{"".join(f'<path d="M{x} 98 q-2 -{h // 2} {b} -{h} q4 {h // 2} 8 {h}Z"/>' for x, h, b in ((30, 30, -6), (44, 40, 4), (58, 26, 8), (200, 24, -4), (214, 32, 5), (396, 30, -6), (410, 42, 3), (424, 28, 8)))}</g>
{stones}<path d="{tunnel}" fill="#4a3020"/><ellipse cx="326" cy="146" rx="32" ry="28" fill="#4a3020"/>{eggs}
{shaded("body", tube(*BODY_), *SKIN, rings(BODY_, 3, 1, "#8a5049", 2, None, 1, -1, .55) + stripe(BODY_, .45, 3, "#f0c9bf"))}
<circle cx="365" cy="196" r="2.400" fill="#3b2220"/><circle cx="354" cy="196" r="2.400" fill="#3b2220"/>"""
save(__file__, ART)
