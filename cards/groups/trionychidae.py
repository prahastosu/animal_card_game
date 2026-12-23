"""Softshell turtle swimming, from above: flat leathery disc without scutes, tube nose, wide webbed feet."""
from _reptile import *

SKIN = ("#a5a868", "#80834a", "#585b30")
DISC = "M0 -92 C44 -94 84 -58 88 -4 C90 46 56 92 0 100 C-56 92 -90 46 -88 -4 C-84 -58 -44 -94 0 -92Z"


def web(x, y, rot, s=1.0):
    return at(x, y, rot, shaded(f"w{x}", "M-8 -12 C14 -22 44 -34 56 -30 C52 -18 62 -12 66 -2 C58 4 60 16 56 26 C40 26 12 16 -8 12Z", *SKIN, line("M4 -4 L52 -26 M6 0 L62 -2 M4 4 L52 22", 2.6, "#585b30")) + "".join(claw(cx, cy, a, 8, 2.4) for cx, cy, a in ((54, -29, -24), (65, -2, 0), (55, 25, 24))), s)


marks = spots([(-34, -50, 9), (28, -44, 8), (-52, 0, 10), (50, 10, 10), (0, -8, 9), (-28, 44, 9), (32, 52, 8), (0, 74, 6), (-6, -70, 6), (-12, 26, 5), (22, 20, 5)], "#6d7040")
ART = f"""<g fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="4" stroke-linecap="round"><path d="M22 70 q16 -12 32 0 t32 0 M340 292 q16 -12 32 0 t32 0 M36 262 q12 -9 24 0 t24 0 M352 40 q12 -9 24 0 t24 0"/></g>
<g transform="translate(206 172) rotate(42) scale(.94)">
<g id="half">{web(58, -62, -38, 1)}{web(56, 66, 46, .95)}</g><use href="#half" transform="scale(-1 1)"/>
<path d="M-9 90 L0 122 L9 90Z" fill="#80834a"/>
{shaded("neck", "M-20 -80 C-20 -110 -26 -124 -22 -140 C-18 -154 -9 -160 -6 -170 L-5 -186 H5 L6 -170 C9 -160 18 -154 22 -140 C26 -124 20 -110 20 -80Z", *SKIN, line("M-22 -140 L-12 -116 M22 -140 L12 -116", 3, "#e6df9a"))}
<circle cx="-3" cy="-184" r="1.500" fill="#33351c"/><circle cx="3" cy="-184" r="1.500" fill="#33351c"/>
<g id="e">{look(15, -147, 5, "#e8d25a", "#33351c")}</g><use href="#e" transform="scale(-1 1)"/>
<path d="{DISC}" fill="#d9d59a"/><path d="{DISC}" fill="#a39f60" transform="scale(.94)"/>{at(0, 0, 0, shaded("disc", DISC, "#b9b574", "#959154", "#6d6a38", marks + line("M-40 -22 C-16 -30 16 -30 40 -22 M-46 22 C-18 12 18 12 46 22", 2.6, "#b9b574")), .86)}
</g>"""
save(__file__, ART)
