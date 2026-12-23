"""Alligator gar hanging just under the surface like a log with teeth."""
from _feather import swell
from _fish import *

OLIVE = fur("#7f8450")
P = [(76, 176, 14), (132, 176, 29), (204, 174, 35), (270, 172, 32), (310, 168, 23), (340, 170, 12), (414, 172, 7)]
diamonds = "".join(f'<path d="M{x + (k % 2) * 9} {y} l9 -8 l9 8 l-9 8Z" fill="none" stroke="#5a5f34" stroke-width="2.2"/>' for k, y in enumerate(range(150, 200, 8)) for x in range(90, 262, 18))
ART = f"""{swell(72, "#a9c9a4")}{bed("#a8965c", "#7a6a3c")}{weed(46, 190)}{weed(66, 130, "#8fb85c")}{weed(420, 120)}{weed(400, 80, "#8fb85c")}
{fan("t", 84, 176, 176, 58, 70, far(OLIVE), 5)}{fan("d", 122, 152, 214, 38, 34, far(OLIVE), 4)}{fan("a", 128, 200, 144, 38, 34, far(OLIVE), 4)}{fan("pf", 288, 194, 62, 40, 30, far(OLIVE), 4)}
{shaded("jaw", tube((318, 184, 9), (360, 184, 6), (408, 182, 4)), *far(OLIVE))}{fangs([(x, 180, -7) for x in range(350, 408, 10)], w=2.2)}
{trunk("body", P, OLIVE, "#eee4bc", diamonds, low=.95, deep=.45)}{fangs([(x, 178, 8) for x in range(344, 412, 10)], w=2.4)}
{fan("p", 264, 194, 118, 48, 34, OLIVE, 5)}{fan("v", 182, 204, 118, 30, 24, OLIVE, 4)}{line("M290 150 C282 164 282 182 292 194", 3, "#4a4f28")}{look(318, 162, 6, "#f0c83c", "#3a3f1c")}{line("M334 176 L410 177", 2.4, "#4a4f28")}<ellipse cx="410" cy="168" rx="2.6" ry="1.8" fill="#3a3f1c"/>"""
save(__file__, ART)
