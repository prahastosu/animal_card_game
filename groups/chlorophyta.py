"""Volvox, a rolling ball of a thousand green cells carrying its daughters inside."""
from _plant import *

ring = lambda r, n, c, d: "".join(f'<circle cx="{r * cos(radians(i * 360 / n + d)):.0f}" cy="{r * sin(radians(i * 360 / n + d)):.0f}" r="{4.6 if r > 90 else 4}" fill="{c}"/>' for i in range(n))
hair = line(" ".join(f"M{122 * cos(radians(i * 10)):.0f} {122 * sin(radians(i * 10)):.0f} L{136 * cos(radians(i * 10 + 5)):.0f} {136 * sin(radians(i * 10 + 5)):.0f}" for i in range(36)), 2.4, "#9cc48a")
girl = lambda n, x, y, r: ball(n, x, y, r, fur("#4f9c3c"), inside="".join(at(x_, y_, 0, f'<circle r="{r * .09:.1f}" fill="#b8e08c"/>') for i in range(16) for x_, y_ in ((r * .75 * sin(i * 2.4) * (i / 16) ** .5, r * .75 * cos(i * 2.4) * (i / 16) ** .5),)))
ART = f"""{close("#bfe0d9", "#e0f1ec")}{at(214, 168, 0, hair + '<circle r="124" fill="#c6e6b0"/><path d="M-20 122 C70 120 124 60 122 -20 C112 40 60 92 -20 122Z" fill="#a3cc8c"/>' + ring(118, 36, "#5fa844", 0) + ring(96, 26, "#7fbf5c", 4) + ring(72, 20, "#7fbf5c", 9) + ring(46, 13, "#7fbf5c", 0) + ring(20, 6, "#7fbf5c", 12))}{girl("g1", 168, 150, 29)}{girl("g2", 254, 132, 24)}{girl("g3", 232, 210, 32)}{girl("g4", 166, 220, 20)}{girl("g5", 208, 100, 16)}
{shine("M118 134 C128 104 152 80 184 70", 9, .7)}{girl("s1", 392, 64, 26)}{girl("s2", 404, 268, 18)}{girl("s3", 40, 288, 15)}{line("M352 160 q18 16 14 40 M376 164 q14 14 10 28", 4, "#ffffff")}"""
save(__file__, ART)
