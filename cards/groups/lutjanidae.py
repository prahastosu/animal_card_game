"""Red snapper over a wreck: sloping forehead, spiky back fin, red to the eyes."""
from _fish import *

RED = fur("#e05048")
P = [(84, 176, 12), (132, 172, 30), (200, 166, 55), (264, 168, 60), (320, 182, 38), (354, 194, 16)]
sc = "".join(line(f"M{x} {y} q8 8 0 16", 2.4, "#b03a34") for k, y in enumerate(range(122, 214, 15)) for x in range(112 + k % 2 * 11, 268, 22))
ART = f"""<rect width="448" height="333" fill="#9fd0dc"/>{ripples((40, 40), (320, 46))}<path d="M250 333 L286 240 C330 214 390 200 460 200 V333Z" fill="#6b8a94"/><g fill="#4f6b76"><circle cx="344" cy="258" r="11"/><circle cx="384" cy="250" r="11"/><circle cx="424" cy="244" r="11"/></g>{line("M286 240 C330 214 390 200 460 200", 6, "#86a4ae")}
{caudal("t", 90, 176, 0, 60, 60, 60, .55, far(RED), 5)}{edge("d", P, 8, 38, lambda t: 12 + 26 * sin(pi * (t * .8 + .1)), far(RED), rays=4, spiny=True)}{edge("a", P, 8, 20, 32, far(RED), side=-1, rays=3)}
{trunk("body", P, RED, "#f7d3c4", sc, low=.95, deep=.5)}{fan("p", 268, 190, 152, 66, 40, fur("#f08a78"), 5)}{fan("v", 262, 222, 124, 44, 28, RED, 4)}
{line("M298 128 C282 158 286 194 306 216", 3.6, "#a83430")}{line("M366 200 C350 212 332 214 318 208", 3.6, "#8a2824")}{look(324, 166, 11, "#f0b03c", "#8a2824")}{"".join(fish(f"f{i}", x, y, 0, .5, fur("#f0c84c")) for i, (x, y) in enumerate(((60, 280), (96, 294), (120, 274), (70, 90))))}"""
save(__file__, ART)
