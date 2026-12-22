"""Stalked jellyfish: a jelly that never swam away, clinging to seagrass with a pompom on every arm."""
from _soft import *

AMB = fur("#e0983c")
pom = lambda x, y: "".join(line(f"M{x:.0f} {y:.0f} l{15 * cos(radians(a)):.0f} {15 * sin(radians(a)):.0f}", 3, "#f7d49c") + f'<circle cx="{x + 16 * cos(radians(a)):.0f}" cy="{y + 16 * sin(radians(a)):.0f}" r="3.600" fill="#fff3d9"/>' for a in range(0, 360, 36)) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#e0983c"/>'
arms = [(radians(a), 1) for a in range(0, 360, 45)]
tips = [(118 * cos(a + .39), 60 * sin(a + .39)) for a, _ in arms]
star = "M" + " ".join(f"{118 * cos(a + .39):.0f} {60 * sin(a + .39):.0f} Q{70 * cos(a + .785):.0f} {36 * sin(a + .785):.0f}" for a, _ in arms) + f" {118 * cos(.39):.0f} {60 * sin(.39):.0f}Z"
ART = f"""{water("#9ad4cc", "#86c4bb")}{ripples((40, 50), (340, 44))}{line("M70 340 C60 240 90 140 60 20 M392 340 C404 240 370 140 398 30", 16, "#6fa35c")}{line("M0 300 C140 250 300 330 448 262", 22, "#5f9048")}{line("M0 294 C140 244 300 324 448 256", 5, "#86b46c")}
{shaded("stalk", tube((226, 286, 20), (222, 262, 11), (230, 220, 12), (226, 176, 24)), *AMB)}{shaded("cup", "M116 118 C126 176 180 214 226 216 C272 214 326 176 336 118Z", *AMB, line("M226 216 V110 M190 210 C160 180 148 150 146 112 M262 210 C292 180 304 150 306 112", 5, "#a8641c"))}
{at(226, 116, 0, "".join(pom(x, y) for x, y in tips if y < 0) + f'<path d="{star}" fill="#f0b45c"/><path d="{star}" transform="scale(.8)" fill="#f7cf8c"/>' + line("M0 0 L64 14 M0 0 L-64 14 M0 0 L64 -14 M0 0 L-64 -14 M0 0 L26 28 M0 0 L-26 28 M0 0 L26 -28 M0 0 L-26 -28", 8, "#c9702c") + '<ellipse rx="20" ry="11" fill="#fff3d9"/><ellipse rx="9" ry="5" fill="#a8501c"/>' + "".join(pom(x, y) for x, y in tips if y >= 0))}"""
save(__file__, ART)
