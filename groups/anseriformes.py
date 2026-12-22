"""Mallard drake on a pond with ducklings in tow."""
from _feather import *

GREY = fur("#b9b3a8")
GREEN = ("#4fa870", "#1f7a4c", "#145234")
CHEST = "#7a4a30"


def duckling(n, x, y, s):
    return at(x, y, 0, shaded(n, "M-34 0 C-36 -14 -26 -20 -14 -20 C-4 -20 0 -22 2 -30 C4 -42 24 -44 28 -30 C30 -20 24 -16 24 -8 C22 4 8 10 -10 10 C-24 10 -32 6 -34 0Z", *fur("#f0cc5a"), '<path d="M-38 -26 H0 C-4 -12 -20 -8 -40 -4Z M0 -48 H22 C20 -36 10 -32 0 -32Z" fill="#7a5a30"/>') + '<path d="M26 -31 L40 -27 Q38 -22 26 -23Z" fill="#c9883c"/><path d="M8 -30 L26 -29" stroke="#5a4020" stroke-width="2.500"/><circle cx="17" cy="-31" r="2.600" fill="#1c140e"/>', s)


ART = f"""{swell(196, "#b9dde3")}{"".join(line(f"M{x} 214 C{x - 4} 170 {x + b} 130 {x + b} {h}", 4, "#6d8f45") + f'<ellipse cx="{x + b}" cy="{h}" rx="6" ry="17" fill="#8a5a30"/>' for x, b, h in ((26, 6, 96), (46, -4, 124), (62, 8, 108)))}
{feathers(132, 200, 164, 212, 6, 46, 15, ("#f7f4ee", "#ddd6ca"))}{line("M126 184 C108 170 104 156 116 148 C124 146 126 154 120 158", 6, "#2f2d33")}
{shaded("body", "M112 206 C116 178 160 164 214 168 C250 170 280 178 298 200 C308 226 284 258 226 260 C164 262 116 248 112 206Z", *GREY, f'<path d="M96 160 H152 C146 200 150 240 160 270 H96Z" fill="#2f2d33"/><path d="M258 150 C246 190 252 236 272 270 H330 V150Z" fill="{CHEST}"/>')}
{folded("w", 254, 204, 6, 132, 58, fur("#9c8a78"), INKS, mark='<path d="M-86 -10 L-54 -4 L-58 14 L-90 6Z" fill="#3a5fc0" stroke="#f7f4ee" stroke-width="3"/>')}
{shaded("neck", tube((276, 206, 30), (286, 166, 20), (292, 136, 22)), *GREEN, '<path d="M240 178 L320 170 L322 183 L240 192Z" fill="#f7f4ee"/>' + f'<path d="M240 190 L324 181 V260 H240Z" fill="{CHEST}"/>')}
{at(300, 126, 2, shaded("bill", "M20 -8 C34 -8 50 0 66 4 C72 8 70 15 62 15 C46 16 30 15 18 13Z", "#f0dc7a", "#d9bd3c", "#a38a24", line("M66 10 C50 10 34 8 20 6", 2, "#8a7420")) + shaded("head", "M-32 2 C-34 -26 -10 -38 10 -32 C28 -26 36 -8 28 8 C18 22 -8 26 -22 18 C-30 14 -32 8 -32 2Z", *GREEN) + look(9, -8, 5, "#4a2c18", "#0f3a26"))}
{duckling("d1", 366, 246, .95)}{duckling("d2", 52, 254, .95)}{duckling("d3", 412, 270, .8)}
{swell(248, "#7fb8c4", 1)}{line("M120 276 h70 M240 292 h80 M40 300 h50 M340 304 h60", 3, "#b9dde3")}"""
save(__file__, ART)
