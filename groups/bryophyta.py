"""Haircap moss, a forest the height of your thumb, shaking spores from its little hooded capsules."""
from _plant import *


def shoot(x, h, c, r=0, cap=0):
    body = "".join(foliage(0, -y, k * 48, 30 - y / h * 6, 8, c, "lance", 0) for y in range(4, h, 11) for k in (1, -1)) + foliage(0, -h, 0, 24, 8, c, "lance", 0) + foliage(0, -h, 24, 22, 8, c, "lance", 0) + foliage(0, -h, -24, 22, 8, c, "lance", 0)
    top = line(f"M0 {-h} C4 {-h - cap * .5:.0f} -4 {-h - cap * .8:.0f} 2 {-h - cap}", 4, "#c9682c") + at(2, -h - cap, 24, '<path d="M-10 4 C-12 -14 -8 -28 0 -34 C8 -28 12 -14 10 4Z" fill="#d98a3c"/><path d="M-10 -4 C-10 -18 -6 -32 0 -46 C6 -32 10 -18 10 -4Z" fill="#f0c97c"/>') if cap else ""
    return at(x, 318, r, top + line(f"M0 0 V{-h}", 5, "#7a6a2c") + body)


ART = f"""{close("#cfe0c9", "#e9f1e2")}<g fill="#b5cfa3"><circle cx="70" cy="286" r="80"/><circle cx="380" cy="290" r="90"/><circle cx="220" cy="300" r="80"/></g>
{shoot(60, 120, "#4f8a3c", -6)}{shoot(392, 116, "#4f8a3c", 6)}{shoot(116, 120, "#5f9c45", -5, 70)}{shoot(334, 112, "#5f9c45", 6, 74)}{shoot(278, 128, "#4f8a3c", 2)}{shoot(170, 114, "#6fae4c", -3)}{shoot(224, 130, "#7fbc58", 0, 92)}{shoot(24, 96, "#6fae4c", -4)}{shoot(424, 92, "#6fae4c", 4)}
{shaded("soil", "M-10 343 V312 C100 300 330 302 458 314 V343Z", *fur("#6f5038"))}<g fill="#d9a83c">{"".join(f'<circle cx="{x}" cy="{y}" r="2.800"/>' for x, y in ((262, 74), (276, 60), (290, 82), (300, 56), (316, 74), (278, 92), (332, 50)))}</g><circle cx="190" cy="222" r="9" fill="#d9f0f7"/><circle cx="187" cy="219" r="3" fill="#fff"/>"""
save(__file__, ART)
