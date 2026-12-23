"""Diplocaulus from above: the boomerang head may have worked like a wing in fast streams."""
from _fish import *

P = [(-176, 0, 3), (-128, 6, 9), (-76, 0, 20), (-10, 0, 31), (44, 0, 27)]
toe = lambda x, y, r: at(x, y, r, "".join(at(0, 0, a, f'<path d="{tube((0, 0, 4.5), (17, 0, 3))}" fill="{MARK}"/>') for a in (-45, -15, 15, 45)))
half = toe(-44, -80, -118) + shaded("a", tube((0, -20, 12), (-18, -52, 9), (-42, -78, 6)), *STONE) + toe(-104, -68, -150) + shaded("l", tube((-60, -14, 11), (-64, -46, 9), (-102, -66, 6)), *STONE)
ART = f"""<rect width="448" height="333" fill="#d6cfc3"/>{line("M0 70 q60 -20 120 0 t120 0 t120 0 t120 0 M0 160 q60 -20 120 0 t120 0 t120 0 t120 0 M0 260 q60 -20 120 0 t120 0 t120 0 t120 0", 4, "#e6e1d8")}<g fill="#b7ad9b"><ellipse cx="60" cy="290" rx="34" ry="16"/><ellipse cx="110" cy="306" rx="22" ry="11"/><ellipse cx="398" cy="46" rx="36" ry="17"/><ellipse cx="350" cy="30" rx="18" ry="9"/></g>
<g transform="translate(222 172) rotate(-18)">{mirror(half)}{shaded("body", tube(*P), *STONE, rings(P, 5, 2, MARK, 4, 38))}
{shaded("head", "M130 0 C130 -22 116 -40 92 -52 C60 -68 26 -92 -4 -124 C-14 -128 -20 -116 -16 -104 C-6 -70 14 -40 34 -24 C42 -14 42 14 34 24 C14 40 -6 70 -16 104 C-20 116 -14 128 -4 124 C26 92 60 68 92 52 C116 40 130 22 130 0Z", *HORN, line("M10 -92 C28 -64 46 -44 66 -32 M10 92 C28 64 46 44 66 32", 3.4, "#a39982"))}{eye(96, -19, 6.5, False)}{eye(96, 19, 6.5, False)}<circle cx="122" cy="-6" r="2" fill="{INK}"/><circle cx="122" cy="6" r="2" fill="{INK}"/></g>{fish("f", 60, 70, -20, .8)}"""
save(__file__, ART)
