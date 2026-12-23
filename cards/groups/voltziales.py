"""Walchia, an early conifer: flat plumes of scaly twigs and upright cones on dry Permian hills."""
from _plant import *

bough_ = lambda x, y, k, L, c, d=0: feather_leaf([(x, y), (x + k * L * .5, y - 10 + d * .5), (x + k * L, y + 10 + d)], 34, 8, c, 2, 62, 7, stem="#5f5747", kind="strap")
cone = lambda n, x, y: shaded(n, f"M{x} {y - 42} C{x + 14} {y - 32} {x + 16} {y - 8} {x + 8} {y} H{x - 8} C{x - 16} {y - 8} {x - 14} {y - 32} {x} {y - 42}Z", *HORN, line(" ".join(f"M{x - 16} {y - a} l16 7 l16 -7" for a in (8, 18, 28, 38)), 3, "#6b6250"))
T = [(224, 296, 15), (224, 160, 10), (224, 26, 4)]
ART = f"""<rect width="448" height="333" fill="#e6e2da"/><path d="M0 230 L70 170 L140 214 L240 160 L330 216 L400 180 L448 206 V333 H0Z" fill="#d0cabd"/><path d="M0 290 C120 278 320 284 448 292 V333 H0Z" fill="#a39982"/>{shaded("trunk", tube(*T), *STONE)}{"".join(bough_(224, y, k, L, c, d) for y, L, c, d in ((222, 172, "#766d59", 26), (178, 160, "#8c826c", 16), (134, 138, "#a39982", 6), (94, 106, "#8c826c", -2), (60, 68, "#a39982", -8)) for k in (1, -1))}{cone("c1", 120, 176)}{cone("c2", 322, 176)}{cone("c3", 166, 88)}{cone("c4", 284, 88)}{cone("c5", 224, 44)}<path d="M170 312 C190 296 206 298 224 300 C244 298 260 298 280 314Z" fill="#a39982"/>"""
save(__file__, ART)
