"""Belemnite darting backwards with hooks on its arms; the bullet-shaped guards in the mud are all it usually leaves."""
from _soft import *

arms = "".join(arm(272, 142 + i * 6, -.36 + i * .12, [.003 * k, .006 * k, -.012 * k, -.03 * k], 140 - abs(i - 3) * 8, 8, ("#b7ad9b", "#8c826c")[i % 2], 0) for i in range(7) for k in (1 if i > 3 else -1,))
hooks = line("M318 114 l8 7 M340 106 l8 7 M322 134 l8 7 M348 130 l8 7 M322 162 l8 7 M348 164 l8 7 M320 186 l8 7 M342 194 l8 7", 3, "#4a4030")
guard = lambda n, x, y, r, s: at(x, y, r, shaded(n, "M-56 0 C-30 -12 20 -14 50 -13 C56 -6 56 6 50 13 C20 14 -30 12 -56 0Z", *HORN) + '<ellipse cx="51" rx="5" ry="13" fill="#6b6250"/>', s)
ART = f"""{sea(22)}{bubbles(400, 56)}{ground(tufts=())}{guard("g1", 90, 300, -8, .8)}{guard("g2", 190, 312, 12, .6)}{guard("g3", 352, 304, 164, .8)}
<path d="M58 160 C64 116 104 92 144 100 C150 130 150 190 144 220 C104 228 64 204 58 160Z" fill="#c2b9a4"/>{arms}{hooks}{shaded("body", "M24 160 C70 126 150 116 226 120 C262 122 290 132 296 158 C292 186 264 200 226 200 C150 204 70 194 24 160Z", *STONE, line("M222 116 C212 140 212 180 222 204", 6, "#766d59") + spots([(100, 140, 7), (130, 132, 6), (160, 142, 8), (190, 132, 6), (120, 156, 5), (178, 158, 6)], "#8c826c"))}{eye(262, 156, 13)}{line("M8 140 h-20 M20 184 h-24 M10 160 h-10", 4, "#ffffff")}"""
save(__file__, ART)
