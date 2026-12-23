"""Prototaxites: an eight-metre trunk with no leaves, towering over ankle-high plants long before trees."""
from _germ import *


def log(n, x, y, h, w):
    return shaded(n, f"M{x - w} {y} C{x - w * .8:.0f} {y - h * .4:.0f} {x - w * .86:.0f} {y - h * .8:.0f} {x - w * .56:.0f} {y - h + 14} C{x - w * .4:.0f} {y - h - 8} {x + w * .4:.0f} {y - h - 8} {x + w * .56:.0f} {y - h + 14} C{x + w * .86:.0f} {y - h * .8:.0f} {x + w * .8:.0f} {y - h * .4:.0f} {x + w} {y}Z", *fur("#9a8f7c"), line(f"M{x - w * .4:.0f} {y - 16} C{x - w * .3:.0f} {y - h * .4:.0f} {x - w * .44:.0f} {y - h * .7:.0f} {x - w * .2:.0f} {y - h + 30} M{x + w * .1:.0f} {y - 30} C{x + w * .2:.0f} {y - h * .5:.0f} {x} {y - h * .7:.0f} {x + w * .16:.0f} {y - h + 40}", 4, "#7a705f"))


sprout = lambda x, y, s: at(x, y, 0, line("M0 0 V-16 M0 -16 L-8 -28 M0 -16 L8 -28", 3, "#7f7766") + '<circle cx="-8" cy="-30" r="4" fill="#6a6252"/><circle cx="8" cy="-30" r="4" fill="#6a6252"/>', s)
ART = f"""<rect width="448" height="333" fill="#e3ded4"/><circle cx="350" cy="70" r="34" fill="#f1ede5"/><path d="M0 214 C90 180 180 200 260 186 C330 176 400 190 448 184 V333 H0Z" fill="#cdc6b8"/>{log("a", 92, 246, 130, 13)}{log("b", 372, 246, 120, 12)}{log("c", 314, 250, 154, 16)}<path d="M0 238 C120 222 330 226 448 236 V333 H0Z" fill="#b5ac9a"/>{log("m", 206, 298, 268, 38)}{line("M170 288 C150 292 140 300 128 300 M242 288 C262 292 270 300 284 300", 12, "#857a68")}<path d="M0 290 C120 280 330 282 448 292 V333 H0Z" fill="#9c927f"/>{"".join(sprout(x, y, s) for x, y, s in ((30, 300, 1), (62, 310, 1.2), (110, 304, .9), (140, 318, 1.1), (262, 312, 1), (300, 302, 1.2), (340, 316, 1), (384, 304, 1.1), (424, 314, 1.2), (190, 322, .9)))}"""
save(__file__, ART)
