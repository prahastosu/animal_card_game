"""Ginkgo in autumn gold: fan leaves unchanged since the Jurassic, and seeds that smell of old butter."""
from _plant import *


def fan_leaf(x, y, r, s, c):
    dark = mix(c, "#8a4a00", .3)
    return at(x, y, r, line("M0 0 V-48", 5, "#a8a03c") + f'<path d="M0 -46 C-20 -56 -52 -66 -66 -88 C-60 -112 -34 -128 -8 -128 L0 -108 L8 -128 C34 -128 60 -112 66 -88 C52 -66 20 -56 0 -46Z" fill="{c}"/>' + line("M-4 -56 L-48 -90 M-3 -58 L-34 -108 M-2 -60 L-16 -116 M2 -60 L16 -116 M3 -58 L34 -108 M4 -56 L48 -90", 2.6, dark), s)


nut = lambda n, x, y: line(f"M{x} {y - 14} C{x - 4} {y - 40} {x + 2} {y - 56} {x} {y - 74}", 4, "#a8a03c") + ball(n, x, y, 18, fur("#f0a04c"))
ART = f"""{close("#c9e0ea", "#e3f0f5")}{stalk([(-10, 60), (110, 74), (230, 58), (350, 72), (460, 52)], 15, "#8a7058")}{"".join(f'<rect x="{x}" y="{y}" width="24" height="17" rx="6" fill="#6f5642"/>' for x, y in ((98, 66), (218, 54), (338, 64)))}
{fan_leaf(110, 78, 148, 1.02, "#f7c93c")}{fan_leaf(110, 78, 212, .98, "#e8b02c")}{fan_leaf(230, 66, 150, 1.05, "#e8b02c")}{fan_leaf(350, 74, 148, .98, "#f7c93c")}{fan_leaf(350, 74, 206, 1.05, "#f7d95c")}{fan_leaf(230, 66, 196, 1.3, "#f7c93c")}{fan_leaf(110, 72, 14, .5, "#f7d95c")}{nut("n1", 288, 148)}{nut("n2", 316, 164)}{at(60, 290, 70, fan_leaf(0, 60, 0, .7, "#f7d95c"))}"""
save(__file__, ART)
