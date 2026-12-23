"""Helicobacter pylori drilling through stomach mucus with a corkscrew body and a bundle of whips."""
from _germ import *


def heli(x, y, r, s, c):
    P = [(i * 14 - 70, 15 * sin(i * .95), 17) for i in range(11)]
    return at(x, y, r, "".join(whip(72, 4, a, 88, germ(c)[2], 7, 40) for a in (-26, -8, 10, 28)) + rod(P, c, 0, 1) , s)


folds = "".join(f'<path d="M{x - 40} 343 V262 C{x - 40} 226 {x + 40} 226 {x + 40} 262 V343Z" fill="{c}"/><path d="M{x - 22} 343 V270 C{x - 22} 250 {x + 4} 246 {x + 8} 254" fill="none" stroke="#fbc4bc" stroke-width="6" stroke-linecap="round"/>' for x, c in ((14, "#e88a86"), (98, "#f09c96"), (182, "#e88a86"), (266, "#f09c96"), (350, "#e88a86"), (434, "#f09c96")))
ART = f"""<rect width="448" height="333" fill="#f7e3b8"/><path d="M0 130 C120 110 320 150 448 126 V333 H0Z" fill="#f7d0c0"/><g fill="#f0c97c">{"".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((40, 40, 9), (120, 26, 6), (400, 40, 10), (330, 24, 6), (60, 100, 6), (420, 100, 7)))}</g>{folds}{heli(300, 84, 158, 1.05, "#4f9c9c")}{heli(104, 200, 122, .8, "#4f9c9c")}{heli(350, 206, 116, .72, "#4f9c9c")}"""
save(__file__, ART)
