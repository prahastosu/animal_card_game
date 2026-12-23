"""Pteranodon soaring: enormous wings, toothless beak, long crest pointing back."""
from _pterosaur import *

BODY = [(196, 226, 5), (212, 214, 15), (234, 196, 20), (256, 172, 13), (272, 152, 9), (286, 138, 9)]
SKULL = "M-10 -14 C-30 -22 -62 -40 -92 -62 C-60 -58 -20 -44 12 -26 C34 -16 80 -2 128 14 C92 14 50 14 22 14 C4 16 -14 12 -16 2 C-18 -6 -14 -10 -10 -14Z"
JAW = "M-6 8 C26 10 74 14 112 20 C76 26 24 26 4 20Z"
ART = f"""{membrane("far", (254, 178), (296, 172), (330, 142), (442, 180), (226, 212), (330, 206), 8, True)}
{line("M206 224 C196 244 188 256 178 270 M216 226 C212 246 204 262 198 278", 5, "#8c826c")}{claw(178, 270, 120, 10, 2.4)}{claw(198, 278, 114, 10, 2.4)}
{trunk("body", BODY)}{membrane("near", (240, 184), (196, 176), (150, 124), (8, 186), (204, 220), (126, 206), 11)}
{at(280, 134, -4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("head", SKULL, *STONE, '<path d="M-100 -70 L-20 -40 L4 -14 L-14 -10Z" fill="#776c57"/>') + eye(12, -8, 5) + '<ellipse cx="52" cy="1" rx="5" ry="1.600" fill="#2f2a1e"/>', 1.08)}
<g fill="none" stroke="#c2baab" stroke-width="5" stroke-linecap="round"><path d="M40 300 q40 -10 80 0 M290 304 q50 -12 104 0 M130 316 q26 -6 52 0"/></g>"""
save(__file__, ART)
