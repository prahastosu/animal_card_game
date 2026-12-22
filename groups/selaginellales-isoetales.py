"""Resurrection plant, before and after rain: a dead brown fist, then a green rosette within hours."""
from _plant import *

arm_ = lambda c, size, pts: feather_leaf(pts, size, 9, c, 2, 48, 6, kind="oval")
dry = "".join(at(0, 0, 0, stalk([(k * 8, 40), (k * w, 14), (k * (w - 4), -26), (k * 6, -44 + j * 8)], 13, c)) for j, (w, c) in enumerate(((56, "#8a6a40"), (42, "#a8824c"), (28, "#8a6a40"), (14, "#c29c60"))) for k in (1, -1))
wet = "".join(arm_(c, 26, [(0, 6), (dx * .5, dy * .7), (dx, dy)]) for dx, dy, c in ((-104, 4, "#3f7a3c"), (104, 4, "#3f7a3c"), (-88, -52, "#4f8f42"), (88, -52, "#4f8f42"), (-44, -92, "#5f9c45"), (44, -92, "#5f9c45"), (0, -108, "#6fae4c"), (-62, 26, "#7fbf54"), (62, 26, "#7fbf54"), (0, 34, "#8fcc60")))
ART = f"""<rect width="448" height="333" fill="#f3e3c3"/><path d="M196 0 H448 V333 H150Z" fill="#cfe3ea"/><path d="M-10 262 C100 246 330 250 458 264 V343 H-10Z" fill="#c99a64"/><path d="M168 254 C260 250 360 252 458 264 V343 H146Z" fill="#96714c"/>{at(82, 236, 0, dry)}{at(304, 232, 0, wet)}<circle cx="60" cy="60" r="27" fill="#f7c93c"/>{line("M60 18 v-10 M60 112 v-10 M18 60 h-8 M112 60 h-10 M90 30 l7 -7 M30 30 l-7 -7 M90 90 l7 7 M30 90 l-7 7", 5, "#f7c93c")}{line("M250 40 l-7 22 M290 24 l-7 22 M334 44 l-7 22 M380 26 l-7 22 M416 60 l-7 22 M224 90 l-7 22 M400 110 l-7 22", 5, "#6fa8cc")}"""
save(__file__, ART)
