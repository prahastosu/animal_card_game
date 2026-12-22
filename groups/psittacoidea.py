"""Scarlet macaw in full flight, seen from above: red, yellow and blue wings, long tail."""
from _feather import *

RED = fur("#e0352c")
BLUEQ = ("#1f5fc0", "#2f7fdc")
half = lambda n: wing(n, [(16, -20, 15), (68, -58, 13), (128, -72, 9), (184, -62, 3)], (92, 0), (80, 70), 17, 21, BLUEQ, ("#f7c52c", "#f0b02c"), RED)
ART = f"""{leaf(24, 300, -40, 1.8)}{leaf(60, 324, -20, 1.6)}{leaf(420, 40, 130, 1.6)}{leaf(438, 80, 160, 1.4)}
<g transform="translate(222 150) rotate(20) scale(.84)">{"".join(plume(x, 60, a, l, 16, c) for x, a, l, c in ((-12, 98, 96, BLUEQ[0]), (12, 82, 96, BLUEQ[0]), (-8, 95, 122, "#b8281f"), (8, 85, 122, "#b8281f"), (0, 90, 144, "#e0352c")))}
{half("w")}<g transform="scale(-1 1)">{half("v")}</g>
{shaded("body", tube((0, 78, 12), (0, 40, 23), (0, 0, 29), (0, -40, 24)), *RED, '<path d="M-30 46 H30 V100 H-30Z" fill="#3f9fe0"/>' + line("M-14 -10 q7 7 14 0 M2 -10 q7 7 14 0 M-8 8 q8 7 16 0", 2.6, "#a8241c"))}
{shaded("bill", "M-13 -86 C-14 -104 -6 -118 0 -122 C6 -118 14 -104 13 -86Z", *fur("#efe3cc"), '<path d="M-8 -108 L0 -126 L8 -108Z" fill="#2f2d33"/>')}{shaded("head", "M0 -96 C22 -96 29 -80 27 -62 C24 -44 12 -36 0 -36 C-12 -36 -24 -44 -27 -62 C-29 -80 -22 -96 0 -96Z", *RED, '<path d="M-32 -92 C-18 -90 -14 -76 -18 -62 L-34 -58Z M32 -92 C18 -90 14 -76 18 -62 L34 -58Z" fill="#fbf4ea"/>')}
{look(-19, -76, 4, "#f3e29a", "#5a4a40")}{look(19, -76, 4, "#f3e29a", "#5a4a40")}</g>"""
save(__file__, ART)
