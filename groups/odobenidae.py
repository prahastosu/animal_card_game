"""Walrus hauled out on the ice: long tusks, moustache of stiff bristles, thick wrinkled hide."""
from _mammal import *

HIDE = fur("#b07a5c")
BODY = [(44, 258, 18), (92, 236, 42), (160, 206, 66), (232, 178, 70), (280, 148, 52), (300, 124, 42)]
FL = "M-14 -14 C14 -20 46 -14 66 0 C72 10 64 16 52 15 C30 18 4 18 -14 14Z"
tusk = lambda n, x, r: at(x, 26, r, shaded(n, "M-7 0 H8 C10 34 8 66 0 96 C-6 66 -8 34 -7 0Z", "#fffdf4", "#f3ead4", "#cdbf9d"))
bristles = "".join(line(f"M{x} {y} q{dx} 10 {dx * 1.6:.0f} 24", 2.400, "#fff2d8") for x, y, dx in ((14, 14, -5), (22, 18, -3), (30, 20, -1), (44, 20, 1), (52, 18, 3), (60, 14, 5)))
ART = f"""<path d="M0 262 H448 V333 H0Z" fill="#7fb8c4"/>{shaded("ice", "M-10 292 C60 280 160 284 250 282 C330 280 400 284 420 296 L396 326 H-10Z", "#ffffff", "#e6f1f4", "#b9d3dc", line("M60 304 h60 M200 308 h80", 3, "#c4dbe3"))}{shaded("ice2", "M408 262 L424 236 L448 244 V276 H404Z", "#ffffff", "#e6f1f4", "#b9d3dc")}
{at(46, 268, 172, shaded("t", FL, *far(HIDE)), .8)}{shaded("a2", tube((284, 190, 34), (318, 246, 20), (322, 272, 15)), *far(HIDE))}{at(330, 276, 4, shaded("f2", FL, *far(HIDE)), .95)}
{trunk("body", BODY, HIDE, "#c99a7c", line("M150 146 q-14 26 -8 54 M186 128 q-14 28 -8 60 M222 114 q-14 28 -8 60 M250 200 q14 14 30 12 M248 214 q16 14 34 10", 3.400, "#8a5a40"), low=.95)}
{shaded("f", tube((232, 212, 36), (246, 254, 24), (250, 276, 18)), *HIDE)}{at(258, 280, 4, shaded("p", FL, *HIDE, line("M34 2 L58 10 M32 8 L52 14", 2.400, "#7a4c34")), 1.08)}
{at(316, 96, 0, shaded("head", "M-44 0 C-46 -36 -14 -56 18 -50 C46 -46 62 -26 62 -6 C62 18 40 34 8 38 C-22 40 -42 24 -44 0Z", *HIDE) + tusk("t1", 26, 5) + tusk("t2", 54, -4) + shaded("m", "M6 4 C6 -12 24 -18 38 -12 C54 -18 74 -8 74 8 C74 26 56 34 40 26 C22 34 6 22 6 4Z", *fur("#cf9f80"), spots([(18, 4, 1.600), (24, 10, 1.600), (30, 4, 1.600), (50, 4, 1.600), (56, 10, 1.600), (62, 4, 1.600)], "#8a5a40")) + bristles + '<path d="M28 -14 Q40 -22 52 -13 Q50 -3 40 -1 Q30 -3 28 -14Z" fill="#4a2e24"/>' + look(18, -24, 5, "#3a1f14", "#5a3626") + look(56, -23, 4.200, "#3a1f14", "#5a3626"), 1.06)}"""
save(__file__, ART)
