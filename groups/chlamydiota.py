"""Chlamydia living inside our cells: small dark spores slip in, swell into pale feeders, then divide."""
from _germ import *

inc = [(x, y) for x, y in ((212, 122), (262, 108), (306, 136), (182, 164), (238, 160), (288, 184), (212, 208), (258, 222), (326, 180), (170, 204))]
ART = f"""{close("#e6eef0", "#f3f7f8")}{skin("M60 176 C48 96 120 34 220 30 C330 24 412 76 408 168 C410 256 330 312 224 306 C130 312 66 262 60 176Z", "#f0b89c", 8)}<path d="M136 164 C132 104 190 72 252 72 C318 74 362 112 360 164 C362 222 312 256 250 256 C186 256 138 222 136 164Z" fill="#fdf3e6" stroke="#c97a5c" stroke-width="5"/>{nucleus(104, 236, 34, "#8a5fa8")}{"".join(ball_germ(x, y, 24, "#8fc0a0", 0, 8) for x, y in inc)}{"".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#2f6f5c"/><circle cx="{x - 2}" cy="{y - 3}" r="2.400" fill="#a8e0c9"/>' for x, y in ((156, 136), (226, 94), (280, 96), (338, 146), (300, 226), (232, 240), (184, 234), (150, 180), (334, 214), (264, 148), (244, 190), (310, 100), (430, 60), (414, 34), (22, 90), (30, 124), (424, 290), (398, 310)))}{line("M392 52 q-12 10 -20 24 M46 118 q14 2 26 10", 4, "#2f6f5c")}"""
save(__file__, ART)
