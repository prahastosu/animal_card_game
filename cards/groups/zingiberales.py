"""Banana plant: hands of fruit curling up over the great purple bud."""
from _plant import *


def nana(x, y, r, s, k=1):
    return at(x, y, r, '<path d="M-7 0 C-26 -24 -26 -62 4 -86 L12 -80 C2 -56 8 -28 11 -2 C8 6 -2 6 -7 0Z" fill="#f7d03c"/><path d="M-1 2 C-14 -24 -12 -58 6 -84 L12 -80 C2 -56 8 -28 11 -2 C8 6 4 6 -1 2Z" fill="#e0ac24"/><path d="M4 -86 L12 -80 L10 -92Z" fill="#5f4a24"/>', s * k, s)


hands = "".join("".join(nana(226 + (i - 3) * 19 * w, y + abs(i - 3) * -3, (i - 3) * 11, s, 1 if i > 3 else -1) for i in (0, 6, 1, 5, 2, 4, 3)) for y, s, w in ((236, .8, .72), (196, .92, .9), (150, 1, 1)))
big = lambda x, y, r, L, c, b: foliage(x, y, r, L, 86, c, "strap", 9, bend=b)
ART = f"""{close("#cfe6cb", "#e4f2e0")}{big(224, 40, -68, 250, "#4f8f42", -50)}{big(224, 40, 68, 250, "#4f8f42", 50)}{big(224, 60, -112, 220, "#5f9c45", -30)}{big(224, 60, 112, 220, "#5f9c45", 30)}{line("M224 -10 V250", 19, "#8fae4c")}{hands}{line("M224 236 V268", 13, "#8fae4c")}{shaded("bud", "M224 252 C250 262 256 292 224 328 C192 292 198 262 224 252Z", *fur("#8a2f56"), line("M224 256 C240 276 240 300 224 324", 3, "#b8587f"))}<path d="M206 262 C178 256 166 268 158 284 C178 286 200 280 214 268Z" fill="#b8406a"/>"""
save(__file__, ART)
