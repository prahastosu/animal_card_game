"""Common blue: sky on top, orange-dotted stone underneath, thumbnail-sized."""
from _bug import *

BLU = fur("#5f8ff0")
UN = fur("#c9b8a0")
ringed = lambda pts, c="#241c1c": "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff"/><circle cx="{x}" cy="{y}" r="4" fill="{c}"/>' for x, y in pts)
stalk = lambda x, b, h: line(f"M{x} 343 C{x + b} {343 - h * .5:.0f} {x - b} {343 - h * .7:.0f} {x} {343 - h}", 6, "#6f9c45")
FORE = "M4 -26 C26 -70 66 -98 104 -96 C116 -88 110 -64 98 -46 C76 -18 40 -6 8 -6Z"
HIND = "M6 -10 C36 -20 74 -12 84 12 C82 40 58 54 38 48 C18 38 8 14 6 -10Z"
half = shaded("h", HIND, *BLU, line("M10 -4 C36 4 58 18 70 34 M8 0 C20 18 30 32 36 44", 2.4, "#3f66c0")) + shaded("f", FORE, *BLU, line("M8 -22 C40 -56 68 -74 98 -82 M10 -14 C40 -26 68 -40 96 -56", 2.4, "#3f66c0")) + f'<path d="{FORE}" fill="none" stroke="#fff" stroke-width="4"/>' + line("M3 -42 C8 -58 16 -68 26 -76", 3, "#3a3a44") + '<circle cx="27" cy="-77" r="4" fill="#3a3a44"/>'
ART = f"""{stalk(300, 14, 130)}{stalk(60, -10, 120)}{stalk(410, 8, 90)}{at(300, 214, 0, "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="9" fill="{c}" transform="rotate({x} {x} {y})"/>' for x, y, c in ((-22, 4, "#f0c02c"), (0, -8, "#f7d45c"), (22, 4, "#f0c02c"), (-12, 14, "#e8a82c"), (12, 14, "#e8a82c"))))}{at(60, 222, 0, '<circle r="17" fill="#c97ad0"/><circle cx="-5" cy="-5" r="6" fill="#dfa0e4"/>')}{at(410, 250, 0, '<circle r="15" fill="#c97ad0"/><circle cx="-4" cy="-5" r="5" fill="#dfa0e4"/>')}{leaf(300, 290, -160, 1.2)}{leaf(62, 290, -30, 1)}
{at(112, 112, -28, flip(half) + shaded("body", tube((0, -28, 8), (0, -6, 8), (0, 32, 4)), *fur("#6f86b8")) + oval("head", 0, -38, 7, 6, fur("#4a4650")), .8)}
{shaded("s1", "M318 178 C270 160 232 96 238 40 C250 24 284 34 312 62 C346 98 350 146 336 176Z", *UN, line("M242 44 C254 28 288 40 314 66", 5, "#fff"))}{ringed(((262, 62), (284, 70), (304, 84), (318, 104), (280, 98), (300, 120)))}
{shaded("s2", "M326 178 C300 144 252 124 216 134 C196 150 204 184 230 200 C264 214 306 204 326 186Z", *UN)}{ringed(((280, 150), (262, 164), (284, 176), (300, 162), (250, 146)))}{"".join(f'<path d="M{x - 7} {y} a8 8 0 0 1 14 0Z" fill="#f0862c" transform="rotate({r} {x} {y})"/><circle cx="{x + dx}" cy="{y + dy}" r="3" fill="#241c1c"/>' for x, y, r, dx, dy in ((226, 146, -60, -6, -3), (218, 162, -80, -7, 0), (222, 180, -110, -6, 4), (238, 194, -140, -4, 6)))}
{legs([[(338, 188), (334, 202), (322, 208)], [(326, 192), (314, 202), (304, 206)]], 4, fur("#8f8a90"))}{shaded("b2", tube((300, 198, 5), (324, 186, 9), (346, 172, 9)), *fur("#a8a0a8"))}{oval("head2", 352, 164, 10, 10, fur("#a8a0a8"))}{facet(355, 162, 5, 6, "#17110d")}{line("M356 154 C366 132 378 118 396 108 M352 154 C358 126 366 108 380 94", 3, "#3a3a44")}<circle cx="397" cy="107" r="4" fill="#3a3a44"/><circle cx="381" cy="93" r="4" fill="#3a3a44"/>"""
save(__file__, ART)
