"""Baker's yeast budding, and the loaf it blew full of bubbles."""
from _germ import *


def yeast(x, y, r, s, c="#f0c878", bud=0):
    a, b, w = germ(c)
    B = ball_germ(0, -50 - bud * .55, bud, c, 0, 5, bud * 1.12) if bud else ""
    scar = f'<circle cx="24" cy="22" r="8" fill="none" stroke="{w}" stroke-width="3"/>'
    return at(x, y, r, B + ball_germ(0, 0, 44, c, 0, 0, 54) + (f'<path d="M-9 -50 Q0 -42 9 -50 L9 -40 H-9Z" fill="{a}"/>' if bud else "") + '<circle cx="-6" cy="14" r="17" fill="#fff" fill-opacity=".7"/>' + nucleus(8, -18, 11, "#8a4fa8") + scar, s)


loaf = shaded("loaf", "M196 290 C170 240 190 180 262 172 C330 160 420 176 430 222 C438 256 430 280 420 296 C340 312 250 308 196 290Z", *fur("#c98240"), line("M250 196 C262 210 262 226 252 240 M300 184 C314 200 314 218 304 234 M352 184 C366 198 366 216 356 232", 13, "#f3cf94"))
slice_ = '<path d="M150 306 V246 C126 226 146 200 180 204 C214 196 246 206 244 228 C242 240 236 244 236 250 V306 C210 316 172 316 150 306Z" fill="#a8622c"/><path d="M160 298 V244 C140 226 156 212 182 214 C208 208 234 214 234 228 C232 238 226 242 226 250 V298 C206 306 176 306 160 298Z" fill="#fbe9c4"/><g fill="#e3c48c">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .75:.0f}"/>' for x, y, r in ((176, 232, 7), (204, 228, 6), (190, 254, 8), (212, 262, 6), (174, 276, 6), (202, 284, 7), (218, 240, 4), (168, 256, 4))) + "</g>"
bub = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".5" stroke="#fff" stroke-width="3"/>'
ART = f"""{close("#f0ddc4", "#f8ecdc")}<path d="M0 290 H448 V333 H0Z" fill="#b8865c"/><path d="M0 290 H448 V298 H0Z" fill="#d0a078"/>{loaf}{slice_}{yeast(96, 128, -34, 1.12, bud=25)}{yeast(240, 92, 40, .82, "#f0b85c", 28)}{yeast(68, 264, 14, .78, "#f0b85c")}{yeast(364, 76, 76, .72, bud=20)}{bub(168, 40, 9)}{bub(30, 40, 11)}{bub(176, 172, 7)}{bub(310, 130, 8)}{bub(420, 134, 9)}{bub(24, 186, 7)}"""
save(__file__, ART)
