"""Tree fern spreading its umbrella in misty forest, bracken curling below."""
from _plant import *

crown_ = "".join(feather_leaf([(224, 116), (224 + dx * .5, 116 + dy * .5 - 34), (224 + dx, 116 + dy)], 36, 9, c, 1, 66, 5) for dx, dy, c in ((-150, 52, "#3f7a3c"), (150, 52, "#3f7a3c"), (-166, -4, "#4f8f42"), (166, -4, "#4f8f42"), (-116, -58, "#5f9c45"), (116, -58, "#5f9c45"), (-52, -86, "#6fae4c"), (52, -86, "#6fae4c"), (-86, 82, "#7fbf54"), (86, 82, "#7fbf54")))
curl = lambda x, y, k: at(x, y, 0, line("M0 0 C-4 -40 -10 -66 4 -78 C22 -88 36 -68 24 -58 C14 -52 8 -62 14 -68", 9, "#8fb84c"), k, abs(k))
T = [(214, 320, 27), (220, 250, 19), (226, 170, 16), (224, 112, 15)]
ART = f"""{outdoors("#dcebe4", "#b9d3bf", "#6f9c4c", "#4f7a3c")}{line("M50 -10 V280 M390 -10 V280 M330 -10 V250", 26, "#c3d9ca")}{shaded("trunk", tube(*T), *fur("#6f4f34"), rings(T, 2, 1, "#4f3622", 1, 30))}{crown_}{curl(92, 316, 1)}{curl(130, 322, -.8)}{curl(340, 318, -1.05)}{curl(300, 324, .7)}"""
save(__file__, ART)
