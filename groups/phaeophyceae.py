"""Giant kelp rising off the sea floor on gas floats, with bladderwrack on the rocks and an otter's favourite urchin."""
from _germ import *


def kelp(x, s, k=1):
    out = line(f"M{x} 343 C{x - 16} 250 {x + 18} 160 {x} -10", 6 * s, "#7a6a24")
    for i in range(9):
        y, f = 306 - i * 38, k if i % 2 else -k
        out += at(x + 3 * sin(i), y, f * 74, f'<path d="M0 -8 C-16 -30 -12 -70 2 -96 C14 -70 18 -34 0 -8Z" fill="{("#a8902c", "#947a24")[i % 2]}"/>' + line("M0 -14 C-3 -40 2 -60 2 -84", 2.6, "#d9c45c") + '<ellipse cy="-4" rx="8" ry="11" fill="#c9ae3c"/>', s)
    return out


wrack = lambda x, y, s, r: at(x, y, r, line("M0 0 C-4 -24 0 -34 -18 -56 M-2 -26 C6 -40 14 -46 22 -62 M-18 -56 L-34 -76 M-18 -56 L-10 -80 M22 -62 L14 -84 M22 -62 L38 -80", 11, "#6f5a1c") + spots([(-12, -46, 5), (4, -40, 5), (-26, -68, 5), (16, -58, 5), (-12, -72, 5), (32, -74, 5)], "#b89c3c"), s)
urch = at(330, 306, 0, line(" ".join(f"M0 0 L{32 * cos(radians(a)):.0f} {32 * sin(radians(a)):.0f}" for a in range(-180, 1, 15)), 4, "#6f3f8a") + '<circle r="18" fill="#8a5aa8"/>')
ART = f"""<rect width="448" height="333" fill="#2f8a94"/><path d="M150 0 H300 L380 333 H70Z" fill="#fff" fill-opacity=".09"/>{kelp(110, .72)}{kelp(400, .8, -1)}{kelp(226, 1.06)}{fish("f1", 316, 110, 0, .8, fur("#f0a04c"))}{fish("f2", 44, 176, 180, .7, fur("#f0a04c"))}<path d="M-10 343 C10 296 90 290 130 320 C190 300 260 318 300 322 C350 300 420 306 458 343Z" fill="#4a5a60"/>{wrack(60, 314, 1, -6)}{wrack(274, 326, .7, 8)}{urch}"""
save(__file__, ART)
