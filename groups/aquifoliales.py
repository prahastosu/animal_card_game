"""Holly in the snow, spines on its lower leaves where deer can reach."""
from _plant import *


def holly(x, y, r, s, c):
    side = [(16, -8), (34, -22), (24, -36), (44, -52), (30, -68), (42, -86), (22, -98), (24, -116), (0, -134)]
    d = lambda k: "M0 0 " + " ".join(f"Q{k * a * .5 + (k * px) * .28:.0f} {(b + py) / 2:.0f} {k * a} {b}" for (px, py), (a, b) in zip([(0, 0)] + side, side)) + " L0 0Z"
    return at(x, y, r, f'<path d="{d(-1)}" fill="{c}"/><path d="{d(1)}" fill="{mix(c, "#0a1a14", .25)}"/>' + line("M0 6 V-122 M0 -28 L-22 -44 M0 -28 L22 -44 M0 -58 L-20 -74 M0 -58 L20 -74 M0 -86 L-12 -100 M0 -86 L12 -100", 3.6, mix(c, "#ffffff", .4)), s)


ART = f"""<rect width="448" height="333" fill="#c3d6e6"/><circle cx="224" cy="166" r="150" fill="#d9e6f0"/><g fill="#fff">{"".join(f'<circle cx="{(i * 97 + 26) % 448}" cy="{(i * 61 + 18) % 333}" r="{3 + i % 3}"/>' for i in range(30))}</g>{stalk([(-10, 40), (110, 90), (224, 130), (340, 90), (460, 50)], 12, "#6f5a48")}{holly(110, 90, -30, .9, "#2f7a4c")}{holly(340, 90, 28, .9, "#2f7a4c")}{holly(216, 134, -62, 1.3, "#2f7a4c")}{holly(232, 134, 62, 1.3, "#2f7a4c")}{holly(214, 144, -140, 1.2, "#3f8f58")}{holly(234, 144, 140, 1.2, "#3f8f58")}{holly(224, 130, 0, .92, "#3f8f58")}{ball("b1", 200, 150, 25, fur("#d9242c"))}{ball("b2", 250, 148, 25, fur("#e0303c"))}{ball("b3", 226, 186, 26, fur("#d9242c"))}{ball("b4", 224, 122, 20, fur("#e0303c"))}<path d="M88 64 C96 50 116 52 122 66 C128 62 138 66 138 74 C120 82 100 78 88 64Z M310 76 C320 62 338 60 346 70 C356 66 364 70 364 76 C346 88 324 86 310 76Z" fill="#fff"/>"""
save(__file__, ART)
