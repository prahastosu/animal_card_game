"""Velvet mite, a walking scrap of red plush, out after the rain."""
from _bug import *

RED = fur("#e0382c")
half = legs([[(34, -66), (62, -104), (70, -134)], [(52, -44), (96, -66), (118, -92)], [(62, 24), (102, 40), (128, 64)], [(48, 58), (80, 88), (92, 120)]], 15, fur("#f0805c"))
fuzz_ = line(" ".join(f"M{66 * cos(radians(a)) * (1 + .1 * sin(radians(a))):.0f} {8 + 82 * sin(radians(a)):.0f} l{8 * cos(radians(a)):.0f} {8 * sin(radians(a)):.0f}" for a in range(0, 360, 9)), 4, "#b32820")
drop = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9eef7" fill-opacity=".8"/><circle cx="{x - r * .3:.0f}" cy="{y - r * .35:.0f}" r="{r * .25:.0f}" fill="#fff"/>'
ART = f"""{floor(("#8fae5c", "#7a9a4a", "#b3cc80"))}{drop(66, 70, 26)}{drop(390, 250, 34)}{drop(104, 280, 16)}{drop(372, 60, 14)}{at(224, 168, 34, f'''{flip(half)}{legs([[(-8, -78), (-16, -100), (-8, -112)], [(8, -78), (16, -100), (8, -112)]], 9, fur("#f0805c"))}{fuzz_}
{shaded("body", "M0 -88 C26 -88 34 -66 48 -54 C72 -34 74 0 66 34 C56 72 30 92 0 92 C-30 92 -56 72 -66 34 C-74 0 -72 -34 -48 -54 C-34 -66 -26 -88 0 -88Z", *RED, line("M-52 -40 Q0 -20 52 -40 M-30 6 q8 10 0 24 M30 6 q-8 10 0 24 M-14 50 q14 10 28 0", 5, "#b32820") + shine("M-46 -14 C-50 6 -46 26 -38 40", 9, .3))}<g fill="#1c0c0a"><circle cx="-13" cy="-68" r="4"/><circle cx="13" cy="-68" r="4"/></g>''', .96)}"""
save(__file__, ART)
