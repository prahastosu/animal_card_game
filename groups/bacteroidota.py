"""Bacteroides in the gut, snipping up the plant fibre we cannot digest ourselves."""
from _germ import *

vil = "".join(f'<path d="M{x - 30} 343 V{y} C{x - 30} {y - 42} {x + 30} {y - 42} {x + 30} {y} V343Z" fill="{c}"/>' + line(f"M{x} 340 V{y + 8}", 7, "#c95f6c") + shine(f"M{x - 17} {y + 40} V{y + 2}", 6, .4) for x, y, c in ((0, 226, "#f09a94"), (66, 250, "#e8877f"), (132, 232, "#f09a94"), (198, 254, "#e8877f"), (264, 236, "#f09a94"), (330, 252, "#e8877f"), (396, 230, "#f09a94"), (452, 250, "#e8877f")))
fibre = line("M-10 60 C80 30 130 100 220 74 C300 50 350 110 460 70", 13, "#7fae4c") + line("M-10 84 C80 54 130 124 210 100", 10, "#a3c96c") + line("M300 100 C350 130 400 120 460 98", 10, "#a3c96c") + line("M226 74 l12 -14 M236 86 l16 -4", 5, "#5f8f3c")
bac = lambda x, y, r, s: at(x, y, r, line(" ".join(f"M{a} {k * 24} l{a % 5 - 2} {k * 11}" for a in range(-34, 36, 11) for k in (1, -1)), 3, "#4a3f8a") + rod([(-34, 0, 25), (34, 0, 25)], "#7f74d6", .85, 1), s)
snip = "".join(at(x, y, r, '<path d="M0 0 h16" stroke="#7fae4c" stroke-width="8" stroke-linecap="round"/>') for x, y, r in ((190, 130, 30), (260, 128, -20), (120, 150, 70), (330, 160, 10), (246, 172, 50)))
ART = f"""<rect width="448" height="333" fill="#fbdcd0"/>{fibre}{snip}{vil}{bac(140, 118, 14, .95)}{bac(282, 98, -20, .95)}{bac(204, 184, 4, .9)}{bac(376, 168, 24, .85)}{bac(56, 172, -28, .82)}"""
save(__file__, ART)
