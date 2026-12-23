"""European starling strutting over the lawn, oil-slick feathers dusted with stars."""
from _feather import *

OIL = ("#5a5a8c", "#32324f", "#1d1c30")
BODY = [(118, 208, 13), (154, 192, 35), (204, 168, 45), (242, 132, 33), (256, 104, 25)]
stars = "".join(f'<path d="M{x} {y} l5 6 l-8 1Z" fill="{c}"/>' for x, y, c in [(140 + (i * 37) % 130, 116 + (i * 53) % 108, ("#f3e6c4", "#e0cfa8")[i % 2]) for i in range(30)])
ART = f"""{ground(**MEADOW)}{line("M356 296 C350 280 364 272 372 282 C380 292 392 284 390 272", 6, "#d98a80")}
{shank("lf", (212, 204), (238, 246), (252, 286), 15, far(OIL), "#b8604c", 1.25)}
{feathers(124, 204, 156, 172, 4, 42, 16, ("#26243a", "#3a3a58"))}
{shaded("body", tube(*BODY), *OIL, '<path d="M206 230 C220 180 226 140 236 90 L300 90 V190 C270 220 236 236 206 230Z" fill="#2f7a6c" fill-opacity=".8"/><path d="M196 236 C206 200 212 180 218 160 L236 170 C232 200 224 220 214 236Z" fill="#6b3f8c" fill-opacity=".8"/>' + stars)}
{shank("l", (180, 210), (184, 252), (160, 289), 18, OIL, "#d9806c", 1.25)}
{folded("w", 226, 160, -22, 132, 58, fur("#44446c"), fur("#5a4a44"), 5, 1, "".join(f'<path d="M{x} {y} l-7 3 l1 -7Z" fill="#f3e6c4"/>' for x, y in ((-20, -8), (-22, 12), (-40, -14), (-42, 4), (-60, -8), (-62, 10), (-80, 0))) + line("M-70 22 C-50 26 -30 26 -14 20", 3, "#c9945c"))}
{at(266, 86, 4, bill("b", 22, 2, 4, 48, 14, fur("#f0c83c")) + shaded("head", "M-28 6 C-30 -16 -8 -26 12 -20 C28 -14 30 2 20 13 C6 22 -24 22 -28 6Z", *OIL, "".join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="#f3e6c4"/>' for x, y in ((-16, -8), (-6, -14), (4, -15), (-18, 4), (-8, -2), (-8, 10), (4, 9)))) + look(8, -4, 5, "#3a2418", "#14132a"))}"""
save(__file__, ART)
