"""Monkey puzzle tree: branches armoured in stiff scale leaves, a dome over the Andean snow line."""
from _plant import *


def rope(pts, w, c):
    return stalk(pts, w, c) + sprig(pts, lambda x, y, r, t: foliage(x, y, r, w * .95, w * .5, c, "egg", 0), 2, 1, lean=44)


tiers = "".join(rope([(224, y), (224 + k * w * .5, y + d * .6), (224 + k * w, y - 6)], 13, c) for y, w, d, c in ((172, 150, 26, "#2f6a3c"), (142, 158, 20, "#3f7a3c"), (114, 142, 14, "#4f8f42"), (88, 112, 6, "#3f7a3c"), (66, 74, -4, "#4f8f42")) for k in (1, -1)) + rope([(224, 80), (224, 50), (224, 24)], 13, "#4f8f42")
T = [(224, 294, 19), (224, 220, 14), (224, 60, 9)]
far_ = lambda x, y, s: at(x, y, 0, line("M0 0 V-90", 8, "#6f8f86") + '<path d="M-54 -84 C-44 -124 44 -124 54 -84 C30 -76 -30 -76 -54 -84Z" fill="#6f9c86"/>', s)
ART = f"""<rect width="448" height="333" fill="#cfe3f0"/><path d="M0 230 L84 110 L150 190 L236 92 L330 200 L392 134 L448 210 V333 H0Z" fill="#9ab0c4"/><path d="M84 110 L56 150 L82 142 L98 156 L116 148Z M236 92 L198 136 L226 126 L244 142 L278 140Z M392 134 L370 160 L392 156 L414 168Z" fill="#fff"/><path d="M0 268 C120 246 320 250 448 270 V333 H0Z" fill="#8fae6c"/><path d="M0 300 C120 290 320 294 448 302 V333 H0Z" fill="#6f9048"/>{far_(56, 276, .9)}{far_(396, 280, 1)}{far_(110, 272, .55)}{shaded("trunk", tube(*T), *fur("#7a6a5c"), rings(T, 2, 1, "#5a4c40", 1, 14))}<path d="M186 312 C200 296 212 300 224 302 C238 300 250 296 264 312 V324 H186Z" fill="#6f9048"/>{tiers}{ball("n1", 92, 124, 13, fur("#a8803c"))}{ball("n2", 346, 118, 13, fur("#a8803c"))}{ball("n3", 296, 78, 11, fur("#a8803c"))}"""
save(__file__, ART)
