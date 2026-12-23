"""Ceratosaurus stalking: blade horn on the nose, deep tail, one row of bony bumps down the back."""
from _card import STONE, ground, save, shaded, smooth
from _theropod import INK, arm, at, bands, body, eye, leg, line, teeth

BODY = [(6, 116, 3), (56, 126, 13), (114, 138, 21), (170, 148, 29), (226, 154, 34), (276, 148, 28), (306, 136, 20), (326, 128, 18)]
HEAD = "M-14 -16 C2 -30 26 -32 46 -27 C66 -25 88 -18 98 -8 C103 0 101 10 94 12 C70 13 44 14 26 18 C2 28 -14 16 -14 -16Z"
JAW = "M0 14 C26 20 60 16 92 14 C92 21 84 27 70 29 C46 33 16 34 2 26Z"
bumps = "".join(f'<path d="M{x + nx * r - 5:.1f} {y + ny * r + 2:.1f} l4 -9 l7 8Z"/>' for x, y, r, nx, ny in smooth(BODY)[6::4])

ART = f"""{ground()}
{leg("far", (216, 164), (246, 206), (222, 246), (246, 287), 25, far=True)}
{arm("arm2", (282, 168), (288, 188), (306, 194), 7, 4, reach=7, nail=6, spread=15, far=True)}
<g fill="#5f5747">{bumps}</g>
{body("body", BODY, bands([(40, 114, 22, 6), (66, 116, 26, 6), (92, 116, 30, 7), (120, 118, 32, 7), (150, 118, 32, 7), (238, 122, 34, 7), (268, 120, 30, 7), (296, 116, 26, 6)]))}
{leg("near", (182, 154), (206, 206), (172, 246), (190, 287), 30)}
{at(328, 122, 8, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + '<path d="M66 -22 C68 -40 80 -52 92 -54 C88 -38 92 -22 94 -10Z" fill="#5f5747"/><path d="M70 -22 C73 -36 80 -45 87 -49 C83 -38 82 -28 82 -18Z" fill="#857b67"/><path d="M18 -26 C18 -38 26 -42 32 -42 C31 -34 34 -30 36 -26Z" fill="#5f5747"/>' + teeth(92, 11, 40, 13, 8, 8) + shaded("head", HEAD, *STONE) + line("M94 11 C72 12 50 13 30 16") + eye(30, -11) + '<ellipse cx="91" cy="-4" rx="3" ry="2" fill="#2f2a1e"/>', 1)}
{arm("arm", (272, 170), (274, 192), (292, 202), 8, 4, reach=8, nail=7, spread=15)}"""
save(__file__, ART)
