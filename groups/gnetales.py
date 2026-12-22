"""Welwitschia of the Namib: two leaves for life, shredded by a thousand years of wind and drinking fog."""
from _plant import *

strap = lambda n, pts, c: shaded(n, tube(*pts), *fur(c), stripe(pts, .4, 3, mix(c, "#ffffff", .3)) + stripe(pts, -.1, 3, mix(c, "#ffffff", .3)) + stripe(pts, -.5, 3, mix(c, "#ffffff", .3)))
back = strap("b1", [(210, 232, 14), (150, 190, 20), (84, 206, 18), (34, 254, 13), (-10, 262, 7)], "#5f8f58") + strap("b2", [(238, 232, 14), (300, 190, 20), (366, 206, 18), (412, 252, 13), (458, 258, 7)], "#5f8f58")
front = strap("f1", [(204, 240, 15), (150, 226, 22), (104, 258, 19), (74, 296, 12), (36, 306, 5)], "#7fae6c") + strap("f2", [(244, 240, 15), (300, 226, 22), (346, 258, 19), (378, 294, 12), (414, 304, 5)], "#7fae6c") + strap("f3", [(224, 244, 14), (208, 262, 20), (186, 296, 15), (150, 316, 6)], "#8fbc78") + strap("f4", [(230, 246, 13), (258, 266, 19), (276, 298, 13), (312, 316, 5)], "#8fbc78")
cone_ = lambda n, x, y, r: at(x, y, r, line("M0 10 V44", 5, "#a85c3c") + shaded(n, "M0 -32 C13 -24 15 0 9 14 H-9 C-15 0 -13 -24 0 -32Z", *fur("#e0785c"), line("M-14 -14 l14 7 l14 -7 M-15 -3 l15 7 l15 -7 M-14 8 l14 7 l14 -7", 3, "#a8442c")))
ART = f"""<rect width="448" height="333" fill="#f7e6cc"/><circle cx="360" cy="66" r="30" fill="#fff3d9"/><path d="M0 190 C70 150 130 128 190 182 C240 150 320 120 448 186 V333 H0Z" fill="#f0b888"/><path d="M190 182 C170 200 160 210 130 230 H0 V190 C70 150 130 128 190 182Z" fill="#e8a470"/><path d="M0 230 C140 214 320 218 448 232 V333 H0Z" fill="#e0b078"/>{back}{cone_("c1", 188, 190, -18)}{cone_("c2", 214, 178, -4)}{cone_("c3", 242, 182, 8)}{cone_("c4", 266, 194, 22)}{shaded("crown", "M168 236 C176 212 210 214 226 222 C244 212 276 214 282 238 C262 264 190 264 168 236Z", *fur("#7a5a40"))}{front}"""
save(__file__, ART)
