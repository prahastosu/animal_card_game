"""Monstera, the Swiss cheese plant, with the creamy hooded bloom that ripens into fruit."""
from _plant import *


def monstera(x, y, r, s, c):
    cuts = "".join(f'<path d="M{k * 100} {yy - 16} C{k * 70} {yy - 18} {k * 46} {yy - 6} {k * 34} {yy + 6} C{k * 52} {yy + 6} {k * 76} {yy} {k * 104} {yy + 4}Z"/>' for yy in (-20, -58, -96) for k in (1, -1))
    holes = "".join(at(k * 17, yy, k * 62, '<ellipse rx="6" ry="11"/>') for yy in (-24, -56, -88) for k in (1, -1))
    n = f"m{x}{y}"
    return at(x, y, r, f'<mask id="{n}"><rect x="-130" y="-180" width="260" height="240" fill="#fff"/><g fill="#000">{cuts}{holes}</g></mask><g mask="url(#{n})"><path d="M0 0 C-20 34 -92 24 -88 -34 C-84 -96 -30 -124 0 -156 C30 -124 84 -96 88 -34 C92 24 20 34 0 0Z" fill="{c}"/><path d="M0 0 V-156 C30 -124 84 -96 88 -34 C92 24 20 34 0 0Z" fill="{mix(c, "#10261a", .2)}"/></g>' + line("M0 0 V-142", 5, mix(c, "#ffffff", .4)), s)


ART = f"""{close("#e8dcc9", "#f5eee1")}{line("M224 340 C200 280 130 260 96 214 M230 340 C250 280 320 260 350 208 M226 340 C224 300 224 260 220 220", 8, "#7fae4c")}{monstera(86, 206, -30, .98, "#3f7a3c")}{monstera(362, 204, 30, .98, "#3f7a3c")}{monstera(222, 214, 0, 1.14, "#4f9048")}
{at(300, 306, 8, line("M0 40 V-10", 11, "#7fae4c") + '<path d="M-6 0 C-44 -30 -44 -90 -6 -122 C4 -110 6 -104 16 -98 C44 -70 40 -24 6 0Z" fill="#fff6dc"/><path d="M-6 0 C-30 -30 -32 -84 -6 -122 C-4 -80 0 -40 6 0Z" fill="#ecdcae"/>' + shaded("spadix", tube((4, -8, 9), (4, -50, 11), (4, -86, 7)), *fur("#d9d07c"), line(" ".join(f"M-8 {y} l12 6 l12 -6" for y in range(-90, 0, 11)), 2.6, "#a89c4c")))}"""
save(__file__, ART)
