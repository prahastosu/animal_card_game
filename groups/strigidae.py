"""Great horned owl awake on its branch: feather horns, yellow glare, barred chest."""
from _feather import *

BROWN = fur("#8a6644")
DARKB = "#4a3424"
bars = "".join(line(f"M{x - 9} {y} q9 7 18 0", 3.4, DARKB) for x, y in ((-24, 158), (0, 162), (24, 158), (-30, 178), (-10, 184), (12, 184), (32, 178), (-24, 202), (0, 206), (24, 202), (-14, 226), (12, 226)))
wingl = shaded("w", "M42 124 C72 138 78 190 60 250 C52 262 44 258 42 246 C36 210 32 160 42 124Z", *fur("#6f5036"), line("M54 150 q6 10 12 8 M50 176 q8 10 18 6 M48 204 q8 10 18 4 M48 228 q6 8 14 4", 3, "#b8926a"))
ART = f"""{moon(364, 72, 40)}{leaf(70, 268, -120, 1)}{leaf(98, 272, -60, .9)}{leaf(400, 262, -50, 1)}
<g transform="translate(224 0)">{feathers(0, 244, 72, 108, 6, 72, 18, ("#6f5036", "#5a402a"))}</g>{bough(256, 250)}
<g transform="translate(224 6)">{shaded("body", "M0 100 C48 100 66 144 62 190 C58 234 30 262 0 262 C-30 262 -58 234 -62 190 C-66 144 -48 100 0 100Z", *fur("#c9a478"), bars)}<g id="wg">{wingl}</g><use href="#wg" transform="scale(-1 1)"/>
{perch(-20, 266, 1.4, "#d9c4a0")}{perch(20, 266, 1.4, "#d9c4a0")}
{shaded("head", "M0 38 C20 38 34 32 58 8 C62 34 64 54 60 82 C54 108 28 124 0 124 C-28 124 -54 108 -60 82 C-64 54 -62 34 -58 8 C-34 32 -20 38 0 38Z", *BROWN)}
<path d="M-2 58 C-18 42 -50 52 -48 82 C-44 106 -16 112 -2 98Z M2 58 C18 42 50 52 48 82 C44 106 16 112 2 98Z" fill="#c98a50" stroke="{DARKB}" stroke-width="3"/><path d="M-26 122 C-12 112 12 112 26 122 C16 134 -16 134 -26 122Z" fill="#f7f4ee"/>
{look(-24, 76, 14, "#f5c52c", DARKB)}{look(24, 76, 14, "#f5c52c", DARKB)}{line("M-46 56 L-6 70 M46 56 L6 70", 6, "#f1e6d0")}<path d="M-7 82 Q0 76 7 82 C8 94 4 102 0 107 C-4 102 -8 94 -7 82Z" fill="#2f2d33"/></g>"""
save(__file__, ART)
