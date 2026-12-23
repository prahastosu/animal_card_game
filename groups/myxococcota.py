"""Myxococcus: when food runs out, thousands of cells climb together and build an orange tree of spores."""
from _germ import *

knob = lambda n, x, y, r: ball(n, x, y, r, fur("#f0862c"), r * 1.12, 0, grains(0, 0, r * .8, r * .85, 14, 3.4, "#f7b46c"))
swarm = "".join(rod([(x, y, 7), (x + 26 * cos(a), y + 14 * sin(a), 7)], "#e8b03c") for i in range(34) for x, y, a in (((i * 67) % 440, 274 + (i * 31) % 56, (i * 1.3) % 3.1),))
ART = f"""{close("#dce6dc", "#eef4ec")}<path d="M-10 262 C100 246 330 250 458 266 V343 H-10Z" fill="#8a6a4c"/>{line("M224 270 C216 220 230 190 224 150 M222 210 C200 180 170 170 150 140 M226 200 C250 170 280 160 300 130 M224 160 C222 120 226 100 224 70", 19, "#f0c07c")}{line("M218 266 C212 220 224 190 219 154", 5, "#fbe3bc")}{line("M70 272 C66 240 74 220 70 200 M380 272 C386 236 376 214 380 190", 13, "#f0c07c")}{knob("k1", 146, 118, 33)}{knob("k2", 304, 108, 35)}{knob("k3", 224, 62, 40)}{knob("k4", 182, 96, 22)}{knob("k5", 264, 92, 22)}{knob("k6", 70, 178, 25)}{knob("k7", 380, 168, 28)}{swarm}"""
save(__file__, ART)
