"""Aquifex country: a near-boiling pool ringed in rainbow, with streamers of heat-loving cells waving in the outflow."""
from _germ import *

pool = "".join(f'<path d="{lobes(170, 170, r, 5, .05, .62, r / 30)}" fill="{c}"/>' for r, c in ((178, "#c9683c"), (158, "#e8943c"), (138, "#f7d05c"), (118, "#8fcf8a"), (98, "#4fbcc4"), (74, "#2f86c9"), (44, "#1f5fa8")))
inner = "".join(rod([(x, y, 13), (x + 44 * cos(a), y + 44 * sin(a), 13)], "#e87a9c", .5) for x, y, a in ((300, 226, -.4), (330, 270, .3), (362, 214, .9), (296, 180, .1), (390, 288, -.6), (276, 280, -.2)))
ART = f"""<rect width="448" height="333" fill="#d9c4a8"/><g fill="#c9b090">{"".join(f'<ellipse cx="{(i * 97) % 448}" cy="{(i * 59 + 20) % 333}" rx="{8 + i % 4 * 4}" ry="{4 + i % 3}"/>' for i in range(22))}</g>{pool}{line("M100 80 q-16 -16 0 -32 t0 -32 M180 70 q-16 -16 0 -32 t0 -32 M250 84 q-16 -16 0 -32 t0 -32", 9, "#ffffff")}{line("M250 206 L270 180 M236 226 L262 262", 5, "#ffffff")}{lens(344, 232, 84, "z", inner, "#dff3f7")}"""
save(__file__, ART)
