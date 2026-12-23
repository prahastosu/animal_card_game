"""Giant sequoia, the bulkiest living thing on Earth, with a deer at its foot for scale."""
from _plant import *

T = [(224, 330, 74), (224, 270, 52), (226, 180, 40), (226, 70, 32), (226, -20, 27)]
grooves = line(" ".join("M" + " L".join(f"{x + nx * r * k:.0f} {y + ny * r * k:.0f}" for x, y, r, nx, ny in smooth(T)) for k in (-.7, -.4, -.1, .2, .5, .78)), 6, "#8a4426")
puff_ = lambda x, y, s, c: at(x, y, 0, f'<path d="M-60 12 C-74 -8 -50 -30 -30 -24 C-20 -44 18 -44 28 -24 C52 -30 72 -6 58 12 C30 24 -34 24 -60 12Z" fill="{c}"/>', s)
fir = lambda x, y, s, c: at(x, y, 0, line("M0 0 V-30", 9, "#6f5038") + "".join(f'<path d="M{-w} {-b} L0 {-b - 58} L{w} {-b}Z" fill="{c}"/>' for w, b in ((44, 22), (36, 54), (26, 86))), s)
ART = f"""{outdoors("#d6e8e6", "#a9c9b0", "#8a9c4c", "#6f7f3c")}{fir(50, 292, 1.05, "#6f9c80")}{fir(120, 288, .8, "#86ae92")}{fir(394, 292, 1.15, "#6f9c80")}{fir(330, 288, .75, "#86ae92")}{line("M200 84 L130 66 M252 60 L330 40 M204 130 L150 122", 12, "#a85c38")}{puff_(120, 64, 1, "#4f8a4c")}{puff_(338, 38, 1.1, "#4f8a4c")}{puff_(140, 122, .7, "#5f9c56")}{shaded("trunk", tube(*T), *fur("#b8643c"), grooves)}{puff_(250, 14, 1.2, "#3f7a42")}{puff_(180, 6, 1, "#4f8a4c")}
{at(344, 300, 0, line("M-13 0 V-18 M-8 0 V-18 M9 0 V-18 M14 0 V-18", 3, "#6f4a2c") + '<path d="M-19 -18 C-18 -32 8 -30 14 -34 L20 -50 C24 -56 34 -52 34 -46 L24 -40 C22 -28 20 -18 14 -16 C4 -14 -10 -14 -19 -18Z" fill="#96643c"/>' + line("M22 -52 l-4 -9 M26 -53 l4 -9", 3, "#6f4a2c"))}<path d="M120 322 C160 300 180 312 224 306 C270 312 290 300 330 322 V333 H120Z" fill="#6f7f3c"/>"""
save(__file__, ART)
