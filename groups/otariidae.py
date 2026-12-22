"""California sea lion sitting tall on its front flippers, small ears, nose in the air."""
from _mammal import *

FUR = fur("#80512f")
BODY = [(66, 272, 13), (110, 256, 32), (164, 224, 47), (212, 182, 46), (244, 134, 34), (258, 98, 25)]
FL = "M-14 -10 C10 -16 44 -10 72 2 C80 8 74 14 64 13 C40 14 10 16 -12 12Z"
ART = f"""{ground(**{"top": "#e2c380", "base": "#c0935a", "tufts": ()})}<path d="M448 286 Q420 280 396 288 T340 296 V306 H448Z" fill="#7fb8c4"/>
{shaded("f2", tube((236, 170, 30), (276, 232, 17), (282, 276, 12)), *far(FUR))}{at(288, 280, 2, shaded("p2", FL, *far(FUR)))}
{at(62, 276, 162, shaded("t2", FL, *far(FUR)), .8)}{at(60, 280, 182, shaded("t1", FL, *FUR, line("M30 0 L64 6 M30 6 L60 10", 2, "#4f2f1a")), .85, -.85)}
{trunk("body", BODY, FUR, "#a5754c", low=1.02)}
{shaded("f", tube((206, 192, 32), (222, 246, 19), (214, 284, 14)), *FUR)}{at(218, 288, 2, shaded("p", FL, *FUR, line("M28 -4 L64 8 M26 4 L58 12", 2, "#4f2f1a")), 1.05)}
{at(274, 74, -28, shaded("head", "M-34 -4 C-34 -34 -6 -44 16 -34 C32 -28 48 -20 66 -14 C76 -8 76 6 66 10 C46 14 28 18 10 26 C-12 34 -34 20 -34 -4Z", *FUR, '<path d="M34 -30 C40 -14 40 4 32 24 H84 V-30Z" fill="#a5754c"/>') + ear("e", -14, -8, -112, 5, 17, FUR, None, .7) + look(20, -16, 6, "#24160f", "#24160f") + nose(68, -8, 5.500, "#231713") + line("M66 4 C56 8 46 8 36 6", 2.400, "#4a2a16") + whiskers(56, 1, 28, "#fff2dc"), 1.08)}"""
save(__file__, ART)
