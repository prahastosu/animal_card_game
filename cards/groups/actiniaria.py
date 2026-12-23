"""Dahlia anemone closing on a shrimp that brushed one stinging arm too many."""
from _soft import *

RED = fur("#d9486c")
shrimp = '<path d="M-34 14 C-28 -18 18 -22 34 0 C20 14 -6 6 -14 22Z" fill="#f0a05c"/><circle cx="25" cy="-4" r="3.400" fill="#17131c"/>' + line("M34 -2 l20 -14 M34 0 l22 -2 M4 8 l0 12 M14 6 l4 12 M-6 8 l-4 10 M-20 -10 q-2 10 4 18 M-6 -14 q0 10 6 18", 3, "#c9702c")
ART = f"""{water("#8fcfd9", "#7cbfcb")}{ripples((40, 44), (330, 60))}{weed(30, 150)}{weed(420, 170)}{bed()}{crown(224, 172, 86, 11, 104, "#c97a9c", 15, .62, 14, "#f7e0ec")}{at(238, 74, -18, shrimp)}
{shaded("body", "M132 170 C128 210 138 256 126 300 C180 314 268 314 322 300 C310 256 320 210 316 170Z", *RED, spots([(x + (i % 2) * 14, y, 5) for i, y in enumerate(range(200, 300, 20)) for x in range(146, 310, 30)], "#f7a8bc"))}<ellipse cx="224" cy="172" rx="96" ry="25" fill="#f0a0b8"/><ellipse cx="224" cy="172" rx="22" ry="8" fill="#8a2440"/>
{crown(224, 186, 92, 9, 78, "#f0b4c9", 17, .85, 12, "#fff3f8")}{line("M206 190 C200 150 190 120 208 90 M250 190 C262 150 276 116 262 88", 15, "#f0b4c9")}"""
save(__file__, ART)
