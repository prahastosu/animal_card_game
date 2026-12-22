"""Great white pelican surfacing with its pouch full: a fishing net built into a beak."""
from _feather import *

ART = f"""{swell(204, "#b9dde3")}
{feathers(74, 206, 166, 200, 6, 44, 17, ("#f7f4ee", "#ddd6ca"))}
{shaded("body", "M56 208 C66 170 120 146 176 150 C226 154 252 178 256 208 C256 244 210 268 156 266 C100 266 58 248 56 208Z", *SNOW, '<path d="M210 196 C230 200 250 214 262 236 L230 270 L190 250Z" fill="#f3d9a0"/>')}
{shaded("neck", tube((222, 206, 28), (250, 170, 18), (240, 126, 14), (252, 92, 15)), *SNOW)}
{folded("w", 200, 192, 6, 148, 78, SNOW, INKS, 5, 3)}
{at(268, 82, 14, shaded("pouch", "M10 4 C60 8 110 10 158 8 C160 40 120 76 76 74 C36 70 8 40 10 4Z", *fur("#f0a83c"), line("M40 14 C44 36 60 56 80 68 M70 14 C74 34 88 50 104 58 M100 14 C104 28 114 38 126 44", 2.600, "#c9802a")) + '<path d="M58 34 C70 24 90 26 100 38 L112 30 V50 L100 42 C88 54 68 52 58 34Z" fill="#c9802a" fill-opacity=".6"/>' + shaded("bu", "M8 -10 C60 -8 120 -2 162 4 C170 8 168 18 160 16 C120 12 60 10 8 10Z", *fur("#d9b0a0"), line("M20 0 C70 2 110 5 152 9", 2.600, "#7f8fa8")) + shaded("head", "M-26 6 C-28 -18 -6 -28 12 -22 C28 -14 28 4 18 16 C4 24 -22 24 -26 6Z", *SNOW, '<path d="M-2 -10 C8 -18 24 -14 30 -4 V20 H10 C2 12 -4 0 -2 -10Z" fill="#f3c0b0"/>') + line("M-22 -8 q-14 4 -20 14 M-20 0 q-12 6 -16 16", 3.500, "#ddd6ca") + look(9, -5, 5, "#8a2f28", "#b8705f"))}
<g fill="#7fb8c4"><path d="M352 184 q-5 9 0 13 q5 -4 0 -13Z M376 170 q-5 9 0 13 q5 -4 0 -13Z M326 196 q-5 9 0 13 q5 -4 0 -13Z"/></g>
{swell(236, "#7fb8c4", 1)}{line("M50 264 h70 M200 280 h90 M330 262 h70 M110 304 h60 M310 304 h50", 3, "#b9dde3")}"""
save(__file__, ART)
