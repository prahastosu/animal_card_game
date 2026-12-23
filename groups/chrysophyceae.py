"""Golden algae: Dinobryon stacked like wine glasses, beside a furry ball of Synura."""
from _germ import *


def goblet(x, y, r, s=1):
    return at(x, y, r, whip(6, -52, -70, 40, "#a8782c", 4, 18, 3) + whip(-4, -52, -96, 24, "#a8782c", 3, 14, 3) + '<path d="M-20 -50 C-12 -30 -20 -18 -8 0 L0 16 L8 0 C20 -18 12 -30 20 -50Z" fill="#fff" fill-opacity=".55" stroke="#8a7a54" stroke-width="3.500" stroke-linejoin="round"/>' + '<ellipse cy="-28" rx="11" ry="18" fill="#f0b42c"/><ellipse cx="-5" cy="-26" rx="4" ry="13" fill="#c9821c"/><circle cx="4" cy="-38" r="3" fill="#d9382c"/>', s)


tree = [(120, 296, 0), (98, 240, -16), (144, 240, 16), (76, 184, -20), (116, 180, 4), (162, 182, 14), (54, 130, -18), (92, 122, -2), (134, 118, 8), (182, 124, 20)]
syn = at(326, 170, 0, "".join(at(0, 0, a, whip(6, -86, -84, 44, "#a8782c", 5, 22, 3) + skin("M0 -20 C-22 -40 -24 -88 0 -92 C24 -88 22 -40 0 -20Z", "#e0a83c", 4) + '<path d="M-7 -36 C-14 -50 -12 -76 -6 -80 Z M7 -36 C14 -50 12 -76 6 -80Z" fill="#a8701c"/>' + line("M-22 -66 l-8 -5 M22 -66 l8 -5 M-20 -50 l-8 -3 M20 -50 l8 -3 M-14 -88 l-5 -8 M14 -88 l5 -8", 2.6, "#8a6a34")) for a in range(0, 360, 36)) + '<circle r="26" fill="#f7d08a"/>')
ART = f"""{water("#cfe8f0", "#b4d9e6")}{"".join(goblet(x, y, r, 1.05) for x, y, r in reversed(tree))}{syn}{ball_germ(404, 40, 12, "#e0a83c")}{ball_germ(250, 300, 12, "#e0a83c")}{ball_germ(408, 300, 9, "#e0a83c")}"""
save(__file__, ART)
