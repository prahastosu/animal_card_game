"""Liverwort: flat forking ribbons with splash cups and little palm-tree umbrellas that carry the spores."""
from _plant import *

lobe = lambda x, y, r, s, c: at(x, y, r, f'<path d="M-14 0 C-30 -26 -34 -50 -46 -74 C-52 -98 -26 -108 -12 -92 C-6 -84 -2 -80 0 -74 C2 -80 6 -84 12 -92 C26 -108 52 -98 46 -74 C34 -50 30 -26 14 0Z" fill="{c}"/>' + line("M0 0 V-46 M0 -46 C-8 -62 -18 -76 -26 -86 M0 -46 C8 -62 18 -76 26 -86", 4, "#4f8a34") + spots([(-14, -40, 2.6), (14, -40, 2.6), (-28, -62, 2.6), (28, -62, 2.6), (-12, -72, 2.6), (12, -72, 2.6)], "#b8dc8c"), s)
umb = lambda x, y, h, s: line(f"M{x} {y} C{x + 4} {y - h * .5:.0f} {x - 4} {y - h * .7:.0f} {x} {y - h}", 7, "#a8c46c") + at(x, y - h, 0, "".join(at(0, 0, a, '<path d="M-5 0 C-7 24 -7 36 0 44 C7 36 7 24 5 0Z" fill="#7fae3c"/>') for a in (-100, -76, -52, 52, 76, 100, -28, 28, 0)) + '<path d="M-22 4 C-22 -14 22 -14 22 4 C12 10 -12 10 -22 4Z" fill="#9ccc5c"/>', s)
cup = lambda x, y: f'<path d="M{x - 17} {y - 12} C{x - 14} {y + 6} {x + 14} {y + 6} {x + 17} {y - 12}Z" fill="#4f8a34"/><ellipse cx="{x}" cy="{y - 12}" rx="17" ry="7" fill="#c6e69a"/><circle cx="{x - 5}" cy="{y - 13}" r="3.400" fill="#4f8a34"/><circle cx="{x + 5}" cy="{y - 12}" r="3.400" fill="#4f8a34"/>'
ART = f"""{close("#c9dcd3", "#e3eee8")}{umb(130, 236, 120, .9)}{umb(212, 240, 172, 1.15)}{umb(300, 236, 138, 1)}{shaded("soil", "M-10 343 V262 C100 236 330 240 458 266 V343Z", *fur("#6f5038"))}
{"".join(lobe(x, y, r, s, c) for x, y, r, s, c in ((70, 312, -58, .95, "#6fae45"), (378, 316, 56, .95, "#6fae45"), (140, 322, -28, 1, "#7fbf54"), (310, 324, 30, 1, "#7fbf54"), (224, 336, 0, 1.08, "#8fcc60")))}{cup(140, 282)}{cup(306, 284)}"""
save(__file__, ART)
