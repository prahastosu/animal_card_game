"""Scallop clapping its way out of a starfish's reach, two rows of blue eyes on the lookout."""
from _soft import *

COR = fur("#e8705c")
n_ = 11
rim = [(150 * sin(radians(a)), -150 * cos(radians(a))) for a in [(-66 + i * 132 / (n_ * 2)) for i in range(n_ * 2 + 1)]]
fan_ = "M-16 26 L-52 30 L-46 6 L" + f"{rim[0][0]:.0f} {rim[0][1]:.0f} " + " ".join(f"Q{rim[i + 1][0] * 1.1:.0f} {rim[i + 1][1] * 1.1:.0f} {rim[i + 2][0]:.0f} {rim[i + 2][1]:.0f}" for i in range(0, n_ * 2, 2)) + " L46 6 L52 30 L16 26Z"
ribs_ = line(" ".join(f"M0 16 L{rim[i][0]:.0f} {rim[i][1]:.0f}" for i in range(2, n_ * 2, 2)), 5, "#b8442f") + line(" ".join("M" + " L".join(f"{x * k:.0f} {y * k:.0f}" for x, y in rim) for k in (.5, .74)), 5, "#f7b8a0")
eyes_ = "".join(line(f"M{x * 1.02:.0f} {y * 1.02:.0f} L{x * 1.15:.0f} {y * 1.15:.0f}", 4, "#f7d9c0") + (f'<circle cx="{x * 1.07:.0f}" cy="{y * 1.07:.0f}" r="5.500" fill="#2f8ae8" stroke="#fff" stroke-width="2"/>' if i % 2 else "") for i, (x, y) in enumerate(rim))
star = "".join(at(0, 0, a, '<path d="M0 -17 C28 -15 52 -8 66 0 C52 8 28 15 0 17Z" fill="#c9562c"/>' + spots([(20, 0, 4), (34, 0, 3), (47, 0, 3)], "#f0a05c")) for a in range(-90, 270, 72)) + '<circle r="17" fill="#c9562c"/><circle r="5" fill="#f0a05c"/>'
ART = f"""{water("#8fd0e0", "#7cc0d2")}{ripples((30, 50), (330, 36))}{bed()}{at(78, 272, 0, star, 1.05, .8)}
{at(256, 192, 40, f'<g transform="rotate(16)">{eyes_}<path d="{fan_}" fill="#a84434"/></g>' + f'<path d="M0 10 L{rim[0][0] * .9:.0f} {rim[0][1] * .98:.0f} L{rim[-1][0] * .98:.0f} {rim[-1][1]:.0f}Z" fill="#f7dcc4"/>' + eyes_ + shaded("shell", fan_, *COR, ribs_), .98)}{line("M176 216 q-22 4 -34 18 M186 240 q-20 10 -26 26 M210 256 q-10 12 -10 26", 5, "#ffffff")}"""
save(__file__, ART)
