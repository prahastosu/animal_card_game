"""Boa constrictor draped over a branch: thick body, tan saddles with dark rims, red tail, arrow-shaped head."""
from _reptile import *

SKIN = ("#d8b58a", "#b88f62", "#80603f")
def saddles(p, a=3, b=None):
    return rings(p, 9, 5, "#5a3726", a, b, 1.1, -.35) + rings(p, 9, 3, "#8f5a3c", a + 1, b, 1.1, -.1)


BODY = [(74, 316, 4), (50, 290, 9), (56, 246, 15), (98, 220, 21), (150, 224, 25), (190, 262, 26), (236, 290, 26), (280, 262, 25), (290, 210, 22), (268, 168, 18), (282, 128, 15), (314, 116, 14)]
HEAD = "M-16 -20 C6 -28 34 -22 56 -10 C68 -4 74 4 70 11 C52 18 22 24 -8 22 C-24 14 -26 -12 -16 -20Z"
ART = f"""{branch()}{leaf(404, 210, -46, 1)}{leaf(24, 262, 60, .9)}{leaf(422, 204, 44, .9)}
{shaded("body", tube(*BODY), *SKIN, saddles(BODY, 16) + rings(BODY, 8, 4, "#9c3524", 1, 16) + stripe(BODY, -.8, 6, "#ead2ac"))}
{at(314, 116, 6, forked(66, 6, 4) + shaded("head", HEAD, *SKIN, '<path d="M-30 -4 C0 -10 30 -8 76 4 V12 C40 2 6 4 -28 10Z" fill="#5a3726"/>') + line("M68 11 C44 13 22 15 4 16", 2.4, "#4a2c1c") + look(28, -5, 5, "#d9a45a", "#4a2c1c", True) + '<ellipse cx="62" cy="1" rx="2" ry="1.400" fill="#4a2c1c"/>', 1.1)}"""
save(__file__, ART)
