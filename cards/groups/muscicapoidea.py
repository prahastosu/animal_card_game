"""European robin singing from a spade handle in the garden."""
from _feather import *

OLIVE = fur("#94805c")
ORNG = "#e8692c"
ART = f"""{ground(top="#8a6a48", base="#6b4e34", tufts=())}{line("M168 210 L190 300", 13, "#c99a5c")}<path d="M170 262 L212 254 L224 312 C206 322 190 320 182 314Z" fill="#8f9aa4"/><path d="M170 262 L186 259 L198 318 L182 314Z" fill="#b3bdc6"/>{line("M128 218 L206 202", 16, "#a87a44")}{line("M130 214 L204 199", 5, "#d9b27c")}
{"".join(at(x, 298, 0, line("M0 0 V-34", 4, "#5a8a38") + leaf(0, -16, -30, .6) + leaf(0, -20, 210, .6) + "".join(f'<ellipse cx="{11 * cos(radians(a)):.0f}" cy="{-42 + 11 * sin(radians(a)):.0f}" rx="8" ry="8" fill="#f7f4ee"/>' for a in range(0, 360, 60)) + '<circle cy="-42" r="6" fill="#f0c22c"/>') for x in (60, 340, 396))}
{shank("lf", (176, 166), (186, 182), (184, 200), 11, far(OLIVE), "#8a6248", 1.15, True)}
{feathers(84, 162, 164, 182, 4, 54, 15, ("#7a6848", "#8f7c58"))}{shaded("body", tube((84, 162, 13), (118, 148, 36), (164, 130, 46), (198, 102, 34)), *OLIVE, f'<path d="M100 196 C140 190 160 160 170 130 L250 100 V200 H100Z" fill="#f3ead8"/><path d="M160 156 C164 120 180 90 196 66 L250 76 V130 C226 164 184 176 160 156Z" fill="{ORNG}"/>')}
{shank("l", (146, 170), (154, 188), (152, 207), 13, fur("#f3ead8"), "#a87a5c", 1.15, True)}{folded("w", 180, 130, -14, 122, 56, fur("#8a7650"), fur("#6b5a3c"), 5, 2)}
{at(214, 74, -20, bill("b", 26, 2, 0, 24, 13, fur("#4a4038"), gape=30) + shaded("head", "M-36 6 C-38 -22 -12 -36 14 -28 C32 -20 36 -2 26 14 C12 30 -30 30 -36 6Z", *OLIVE, f'<path d="M40 -22 C16 -26 -6 -14 -10 6 C-14 20 -24 28 -34 36 H40Z" fill="{ORNG}"/>') + look(9, -6, 6, "#1c1410", "#7a3a1c"))}
<g fill="#7a6848"><ellipse cx="286" cy="66" rx="7" ry="5"/><ellipse cx="318" cy="36" rx="7" ry="5"/><ellipse cx="342" cy="84" rx="7" ry="5"/></g>{line("M292 64 V36 q10 2 12 12 M324 34 V10 q10 2 12 12 M348 82 V54 q10 2 12 12", 3, "#7a6848")}"""
save(__file__, ART)
