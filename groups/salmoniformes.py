"""Atlantic salmon hurling itself up a waterfall on its way home to spawn."""
from _feather import swell
from _fish import *

SILV = fur("#9aa8b0", .4, .3)
P = [(-128, 0, 9), (-84, 0, 22), (-20, -2, 37), (44, 0, 36), (92, 4, 24), (118, 8, 10)]
speck = spots([(-60, -12, 3), (-40, -20, 3), (-22, -14, 3), (-4, -24, 3), (14, -14, 3), (32, -22, 3), (48, -10, 3), (-10, -4, 3), (26, -4, 3), (-46, -6, 3), (70, -14, 2.6), (84, -6, 2.6)], "#3f4a52")
ART = f"""<path d="M300 -10 H458 V343 H270 C250 250 268 120 300 -10Z" fill="#a9d6e2"/>{line("M330 0 C300 100 296 200 306 330 M370 0 C344 110 340 220 346 330 M410 0 C392 120 388 220 392 330", 7, "#e6f5f8")}{shaded("cliff", "M448 70 C416 74 404 96 410 130 L396 190 L418 250 L404 340 H460 V70Z", *fur("#7a7a78"))}
<g transform="translate(200 158) rotate(-34) scale(1.12)">{caudal("t", -122, 0, 0, 52, 50, 50, .6, far(SILV), 5)}{fan("d", -8, -30, 232, 42, 38, far(SILV), 5)}{fan("ad", -76, -16, 214, 18, 14, far(SILV), 0)}{fan("a", -62, 18, 130, 34, 28, far(SILV), 4)}
{trunk("body", P, SILV, "#f7f4ee", speck + '<path d="M-130 4 C-60 -4 40 0 90 8" fill="none" stroke="#d98a94" stroke-width="7" stroke-opacity=".7"/>', low=.95, deep=.5)}{fan("p", 56, 24, 124, 40, 26, SILV, 4)}{fan("v", -18, 32, 130, 28, 22, SILV, 3)}
{line("M72 -20 C60 -4 62 14 72 26", 3, "#5f6e78")}<path d="M128 8 C114 8 100 12 92 20 C102 28 116 26 124 20Z" fill="#8a4a50"/>{shaded("jaw", tube((88, 22, 8), (108, 26, 6), (124, 20, 3)), *far(SILV))}{look(94, -3, 5.5, "#f0d88c", "#39434a")}</g>
{swell(276, "#5fa8bc")}<path d="M20 296 C26 256 44 262 52 274 C58 236 78 238 84 262 C98 240 114 250 116 272 C128 262 140 272 146 296Z M240 300 C246 268 262 276 270 286 C280 256 300 262 306 284 C322 262 340 274 346 292 C364 272 384 282 392 304Z" fill="#f0f9fb"/>{swell(296, "#4a90a6", 1)}
<g fill="#f0f9fb"><circle cx="60" cy="222" r="5"/><circle cx="92" cy="216" r="4"/><circle cx="40" cy="238" r="3"/><circle cx="128" cy="238" r="4"/><circle cx="150" cy="262" r="3"/></g>"""
save(__file__, ART)
