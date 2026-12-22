"""Ground pangolin walking on its hind legs, front claws held up, heavy tail for balance."""
from _mammal import *

PLATE = fur("#a87a48")
SKIN = fur("#d3a98a")
BODY = [(26, 254, 7), (76, 262, 18), (132, 236, 33), (184, 192, 45), (232, 152, 38), (264, 132, 24)]


def scales(points, step, rows, size):
    out = ""
    for i, (x, y, r, nx, ny) in enumerate(smooth(points)[2::step]):
        a = degrees(atan2(nx, -ny)) + 180
        for off in rows[i % 2]:
            k = size * r / 45 + .28
            out += at(round(x + nx * r * off, 1), round(y + ny * r * off, 1), round(a, 1), f'<path d="M-12 -11 C4 -13 16 -7 22 0 C16 7 4 13 -12 11Z" fill="{PLATE[i % 2]}" stroke="{PLATE[2]}" stroke-width="2.200"/>', round(k, 2))
    return out


ART = f"""{ground(**SAVANNA)}
{paw("hf", [(170, 222), (202, 250), (194, 285)], 20, far(SKIN), claws="#5d4634")}
{shaded("af", tube((246, 168, 13), (282, 192, 9), (304, 184, 6)), *far(SKIN))}{claw(304, 182, -10, 17, 3, "#4a3828")}{claw(304, 186, 16, 18, 3, "#4a3828")}
{shaded("body", tube(*BODY), *PLATE, scales(BODY, 3, ((-.1, .5, 1), (.2, .78)), .95) + '<path d="M262 160 C240 190 214 226 170 246 L190 262 L290 190Z" fill="#d3a98a"/>')}
{paw("h", [(154, 218), (190, 252), (172, 288)], 30, SKIN, claws="#5d4634")}
{shaded("a", tube((228, 166, 19), (262, 206, 12), (292, 200, 8)), *PLATE)}{claw(292, 196, -14, 20, 3.600, "#4a3828")}{claw(293, 201, 8, 22, 3.600, "#4a3828")}{claw(291, 206, 30, 18, 3.400, "#4a3828")}
{at(288, 118, 20, shaded("head", "M-30 -18 C-16 -32 10 -28 30 -18 C48 -10 66 2 72 10 C74 18 64 22 52 20 C26 26 -8 26 -24 16 C-36 8 -38 -8 -30 -18Z", *SKIN, f'<path d="M-40 -40 H34 L48 -10 C28 -14 4 -10 -8 0 C-14 6 -20 14 -40 20Z" fill="{PLATE[1]}"/>' + line("M-12 -26 q10 10 4 20 M6 -26 q10 8 6 16 M22 -20 q8 6 6 10", 2.200, PLATE[2])) + '<ellipse cx="-10" cy="4" rx="5" ry="8" fill="#b98468"/>' + look(20, -3, 4.200, "#1c130d", "#7a553c") + nose(70, 12, 4.500, "#3a2720"))}"""
save(__file__, ART)
