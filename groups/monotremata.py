"""Platypus diving: duck bill, beaver tail, webbed feet."""
from _mammal import *

FUR = fur("#7c5436")
BODY = [(104, 186, 20), (146, 182, 36), (204, 180, 42), (256, 172, 34), (292, 160, 26)]
TAIL = "M118 168 C94 158 58 156 32 170 C14 182 14 204 32 212 C60 222 96 214 120 202Z"
BILL = ("#5e6470", "#444a56", "#2c313b")


def web(x, y, rot, s=1.0):
    return at(x, y, rot, '<path d="M-8 -8 C6 -14 22 -22 34 -22 L38 -11 L46 -3 L44 6 L42 15 L30 22 C16 18 2 12 -8 8Z" fill="#444a56"/>' + line("M2 -4 L32 -19 M6 0 L42 1 M2 4 L30 18", 2.6, "#5e6470") + "".join(claw(px, py, a, 7, 2, "#e8dcc0") for px, py, a in ((34, -21, -25), (45, -2, 0), (32, 20, 28))), s)


ART = f"""{sea(34, "#bfdfe0", "#f4fbfb")}{bubbles(404, 92, "#f4fbfb")}
<path d="M0 306 C90 296 220 302 300 296 C360 292 410 298 448 296 V333 H0Z" fill="#a58a5e"/>
{web(262, 224, 54, .8)}{web(140, 232, 120, .8)}
{shaded("tail", TAIL, *fur("#6a4529"), line("M30 178 L52 208 M52 166 L76 212 M74 162 L98 208 M30 204 L58 164 M52 212 L82 162 M76 212 L104 168", 2, "#4b2f1a"))}
{trunk("body", BODY, FUR, "#d9b98c")}
{web(232, 214, 70, 1.15)}{web(112, 212, 140, 1.1)}
{at(302, 156, 8, shaded("bill", "M14 -14 C34 -16 56 -16 84 -10 C104 -6 108 10 92 14 C66 20 38 20 14 18Z", *BILL, line("M100 6 C70 8 44 8 20 8", 2.2, "#2c313b")) + shaded("head", "M-26 -22 C-10 -34 14 -32 24 -20 C30 -8 30 10 22 20 C6 26 -16 26 -28 18Z", *FUR) + '<ellipse cx="6" cy="-12" rx="7" ry="4" fill="#d9b98c"/>' + look(8, -9, 4.2, "#3a2414", "#2c1a0e") + '<ellipse cx="82" cy="-6" rx="3" ry="1.600" fill="#1c2028"/><path d="M22 -20 C32 -14 32 14 22 20 C38 18 38 -18 22 -20Z" fill="#5e6470"/>', 1.08)}"""
save(__file__, ART)
