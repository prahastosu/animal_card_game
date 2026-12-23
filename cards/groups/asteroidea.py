"""Common starfish hauling a mussel open with hundreds of tube feet, about to push its stomach inside."""
from _soft import *

ORG = fur("#f0862c")
pts = []
for i in range(5):
    a = radians(-90 + i * 72)
    for r, d in ((138, -.09), (144, 0), (138, .09)):
        pts.append((r * cos(a + d), r * sin(a + d)))
    pts.append((50 * cos(a + radians(36)), 50 * sin(a + radians(36))))
BODY = "M" + f"{pts[-1][0]:.0f} {pts[-1][1]:.0f} " + " ".join(f"Q{(x1 * .55 + ox * .5):.0f} {(y1 * .55 + oy * .5):.0f} {x1:.0f} {y1:.0f} Q{x2 * 1.08:.0f} {y2 * 1.08:.0f} {x3:.0f} {y3:.0f} Q{(x3 * .55 + nx * .5):.0f} {(y3 * .55 + ny * .5):.0f} {nx:.0f} {ny:.0f}" for i in range(5) for (ox, oy), (x1, y1), (x2, y2), (x3, y3), (nx, ny) in ((pts[i * 4 - 1], *pts[i * 4:i * 4 + 4]),)) + "Z"
bumps = "".join(at(0, 0, a, spots([(22 + j * 17, 0, 5.4 - j * .5) for j in range(7)], "#ffd9a0") + spots([(36 + j * 17, k * (15 - j * 2.4), 3.6 - j * .3) for j in range(5) for k in (1, -1)], "#ffd9a0")) for a in range(-90, 270, 72))
feet = "".join(at(0, 0, a, line(" ".join(f"M{40 + j * 14} 0 L{44 + j * 14} {k * (40 - j * 4)}" for j in range(7) for k in (1, -1)), 3.4, "#f7dcc0")) for a in range(-90, 270, 72))
mussel = lambda n: shaded(n + "a", "M-132 0 C-96 -50 20 -64 92 -44 C116 -34 126 -14 126 0Z", "#9ab4e6", "#33456f", "#1d2745", line("M-110 -6 C-70 -36 20 -46 84 -28 M-76 -6 C-40 -24 20 -28 66 -16", 4, "#6f8ac0")) + '<path d="M-126 2 L126 2 L120 12 L-110 12Z" fill="#f0964c"/>' + shaded(n + "b", "M-126 14 C-90 56 20 68 90 50 C112 42 122 26 124 14Z", "#9ab4e6", "#33456f", "#1d2745", line("M-96 22 C-50 48 20 54 80 38", 4, "#6f8ac0"))
ART = f"""{floor(("#8fa8ac", "#7a9398", "#a9bfc2"))}{at(60, 60, 20, mussel("m1"), .3)}{at(396, 280, -30, mussel("m2"), .3)}{at(222, 210, -16, mussel("m3"), 1.1)}{at(224, 172, 10, feet + shaded("star", BODY, *ORG, bumps))}"""
save(__file__, ART)
