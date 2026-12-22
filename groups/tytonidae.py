"""Barn owl swooping silently at night: white heart face, golden wings, legs reaching."""
from _feather import *

GOLD = fur("#d9a860")
half = wing("w", [(20, 122, 18), (76, 84, 14), (138, 66, 9), (196, 34, 3)], (100, -26), (92, 66), 15, 21, ("#e6cfa0", "#c99a5c"), ("#e0b878", "#d9a860"), GOLD)
ART = f"""<rect width="448" height="333" fill="#2f3f66"/>{moon(76, 66)}{"".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#f7f4ee"/>' for x, y in ((150, 30), (230, 20), (320, 40), (400, 24), (30, 150), (420, 230), (60, 250), (350, 256)))}<path d="M0 300 C90 282 180 306 270 294 C340 286 400 300 448 290 V333 H0Z" fill="#1f3a35"/>
<g transform="translate(224 34) scale(.86)">{half}<g transform="scale(-1 1)">{half.replace("w-lit", "v-lit").replace('"w"', '"v"').replace("(#w)", "(#v)")}</g>
{feathers(0, 204, 60, 120, 7, 50, 17, ("#e6cfa0", "#c99a5c"))}
{shaded("body", "M0 92 C36 92 46 132 42 170 C38 208 20 232 0 232 C-20 232 -38 208 -42 170 C-46 132 -36 92 0 92Z", *SNOW, spots([(x, y, 2.4) for x, y in ((-18, 150), (0, 156), (18, 150), (-24, 172), (-8, 176), (10, 176), (26, 172), (-14, 196), (4, 200), (18, 194))], "#8a6a48"))}
{"".join(shaded(f"t{s}", tube((s * 16, 210, 12), (s * 20, 236, 8), (s * 22, 254, 5)), *SNOW) + "".join(claw(s * 22 + d, 256, 90 - d * 2, 17, 3.2, "#1b1a1f") for d in (-7, 0, 7)) for s in (-1, 1))}
{shaded("head", "M0 34 C40 34 54 58 48 84 C42 106 22 120 0 120 C-22 120 -42 106 -48 84 C-54 58 -40 34 0 34Z", *GOLD)}
<path d="M0 52 C10 36 42 40 40 70 C38 92 16 106 0 114 C-16 106 -38 92 -40 70 C-42 40 -10 36 0 52Z" fill="#fbf7ee" stroke="#a8743c" stroke-width="3"/>
<ellipse cx="-17" cy="72" rx="7" ry="8.500" fill="#1b1512"/><ellipse cx="17" cy="72" rx="7" ry="8.500" fill="#1b1512"/><circle cx="-15" cy="69" r="2.200" fill="#fff"/><circle cx="19" cy="69" r="2.200" fill="#fff"/><path d="M0 56 V80" stroke="#e0d2b8" stroke-width="5" stroke-linecap="round"/><path d="M-5 80 Q0 76 5 80 L0 95Z" fill="#d9a890"/></g>"""
save(__file__, ART)
