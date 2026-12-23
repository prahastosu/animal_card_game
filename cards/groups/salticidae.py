"""Peacock spider mid-dance: fan up, two legs waving, four eyes on his date."""
from _bug import *

BR = fur("#5f5048")
wedge = lambda r, a, b, c: f'<path d="M0 0 L{r * cos(radians(a)):.0f} {r * sin(radians(a)):.0f} A{r} {r} 0 0 1 {r * cos(radians(b)):.0f} {r * sin(radians(b)):.0f}Z" fill="{c}"/>'
ring = lambda r, c: wedge(r, -168, -12, c)
stripes_ = "".join(wedge(102, -90 + s * a - 5, -90 + s * a + 5, "#e8402c") for a in (14, 40, 66) for s in (1, -1))
half = legs([[(34, 206), (92, 176), (128, 92), (124, 52)]], 13, ("", "#2b2622", "#f7f3e8")) + legs([[(36, 222), (84, 200), (108, 262), (124, 288)], [(30, 228), (64, 222), (76, 268), (84, 290)]], 14, BR) + legs([[(20, 236), (38, 250), (36, 288)]], 14, BR)
face = facet(0, 0, 17, 18, "#14201c") + '<circle r="21" fill="none" stroke="#e8c9a0" stroke-width="4"/>'
ART = f"""{big_leaf("#a9cf84", "#8fba68")}{at(224, 186, 0, ring(142, "#2f6fd0") + ring(126, "#f0a02c") + ring(114, "#38b8d8") + stripes_ + ring(46, "#2f6fd0"))}{at(224, 0, 0, flip(half))}
{shaded("face", "M170 212 C166 172 190 154 224 154 C258 154 282 172 278 212 C274 246 250 260 224 260 C198 260 174 246 170 212Z", *BR, '<path d="M160 222 C190 240 258 240 288 222 V270 H160Z" fill="#f7f3e8"/>')}{at(204, 200, 0, face)}{at(244, 200, 0, face)}{facet(178, 190, 7, 8, "#14201c")}{facet(270, 190, 7, 8, "#14201c")}{line("M214 246 v14 M234 246 v14", 9, "#e8e0d0")}"""
save(__file__, ART)
