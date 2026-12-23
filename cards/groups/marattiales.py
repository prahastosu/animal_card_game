"""King fern unrolling a fiddlehead as thick as an arm; its open fronds are the largest of any fern."""
from _plant import *

spiral = [(238 + (62 * .80 ** (i * .5)) * cos(radians(180 + i * 45)), 118 + (62 * .80 ** (i * .5)) * sin(radians(180 + i * 45)), 25 * .885 ** i) for i in range(0, 14)]
P = [(196, 330, 29), (190, 270, 28), (178, 200, 27)] + spiral
nubs = sprig([(x, y) for x, y, _ in P[1:12]], lambda x, y, r, t: at(x, y, r, f'<path d="M-7 0 C-10 {-34 + t * 18:.0f} 6 {-40 + t * 18:.0f} 8 {-30 + t * 16:.0f} C12 -18 8 -8 7 0Z" fill="#8fb84c"/>') if t > .16 else "", 5, 4, lean=88)
ART = f"""{close("#bcd6c4", "#d6e8da")}{feather_leaf([(120, 330), (70, 230), (40, 130), (60, 40)], 58, 19, "#3f7a3c", 3, 62, 8)}{feather_leaf([(300, 330), (352, 240), (396, 150), (384, 50)], 62, 20, "#3f7a3c", 3, 62, 8)}{feather_leaf([(260, 340), (320, 280), (390, 250), (450, 250)], 52, 18, "#5f9c45", 3, 60, 8)}{feather_leaf([(160, 340), (100, 290), (40, 270), (-10, 280)], 52, 18, "#5f9c45", 3, 60, 8)}
{shaded("fiddle", tube(*P), *fur("#6f9c3c"), rings(P, 5, 2, "#4f7a2c", 4, 90))}{nubs}<path d="M130 343 C140 306 170 300 196 304 C226 298 262 306 270 343Z" fill="#6f5038"/>"""
save(__file__, ART)
