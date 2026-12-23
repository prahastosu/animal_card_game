"""Deinococcus radiodurans shrugging off radiation that would kill a person a thousand times over."""
from _germ import *

tref = at(62, 62, 0, '<circle r="42" fill="#f7d02c"/>' + "".join(at(0, 0, a, '<path d="M-6 -11 L-18 -31 A36 36 0 0 1 18 -31 L6 -11 A12 12 0 0 0 -6 -11Z" fill="#2a2420"/>') for a in (0, 120, 240)) + '<circle r="7" fill="#2a2420"/>')
ray = lambda x, y, a, L: at(x, y, a, line("M" + " L".join(f"{d} {9 * (1 if i % 2 else -1)}" for i, d in enumerate(range(0, L, 16))), 5, "#f0a82c"))
quad = "".join(ball_germ(268 + a, 184 + b, 70, "#e0607c", 1.02, 0) for a, b in ((-56, -56), (56, -56), (-56, 56), (56, 56)))
patch = lambda x, y, r: at(x, y, r, '<rect x="-13" y="-6" width="26" height="12" rx="6" fill="#ffe6b8" stroke="#c9945c" stroke-width="2"/><rect x="-5" y="-4" width="10" height="8" fill="#f0c48c"/>')
ART = f"""{close("#e3e6ee", "#f1f3f8")}{tref}{ray(112, 86, 26, 90)}{ray(84, 116, 60, 100)}{ray(116, 58, 4, 120)}{quad}{line("M268 60 V308 M144 184 H392", 7, "#7a2444")}{patch(232, 122, 20)}{patch(316, 130, -30)}{patch(226, 240, -16)}{patch(330, 250, 28)}{line("M160 60 l14 -16 M130 220 l-22 6 M150 250 l-18 14", 5, "#f0a82c")}"""
save(__file__, ART)
