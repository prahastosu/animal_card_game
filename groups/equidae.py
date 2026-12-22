"""Plains zebra at a gallop: stripes that wrap the body, bristly mane."""
from _mammal import *

HIDE = fur("#f4efe6", .5, .2)
INKY = "#2a2524"
BODY = [(106, 148, 33), (146, 144, 42), (204, 150, 43), (256, 144, 39)]
NECK = [(240, 146, 36), (284, 112, 26), (314, 76, 20)]
fine = lambda pts: [p[:3] for p in smooth(pts)[::3]]  # more points, so the stripes can be thinner
r = lambda pts, step=7, w=3, a=2: rings(fine(pts), step, w, INKY, a)


def striped(n, joints, w, tones, rot):
    k = len(joints) - 1
    pts = [(*p, w * (1 - .66 * min(1, i / (k - 1)))) for i, p in enumerate(joints)]
    return hoof(n, joints, w, tones, r(pts, 8, 3, 6), "#3a2f28", rot=rot)


ART = f"""{ground(**SAVANNA)}<path d="M40 296 q-20 -16 -40 -4 v8 h50Z M110 296 q-14 -12 -30 0Z" fill="#dcc48c"/>
{tailed("tail", [(84, 132, 7), (52, 128, 6), (26, 146, 9), (8, 168, 4)], HIDE, '<path d="M-10 110 H44 V190 H-10Z" fill="#2a2524"/>')}
{striped("hf", [(128, 166), (106, 204), (66, 214), (38, 240)], 19, far(HIDE), 64)}{striped("af", [(258, 160), (306, 180), (342, 162), (368, 182)], 15, far(HIDE), -40)}
{shaded("body", tube(*BODY), *HIDE, r(BODY, 8, 3, 6))}
{"".join(at(x, y, a, f'<path d="M-12 -3.500 L15 -3 L15 3 L-12 3.500Z" fill="{(INKY, "#f4efe6")[i // 4 % 2]}"/>') for i, (x, y, a) in enumerate(back(fine(NECK), 14, None, 1)))}
{shaded("neck", tube(*NECK), *HIDE, r(NECK, 7, 3, 3))}
{striped("h", [(114, 158), (118, 214), (78, 236), (52, 266)], 32, HIDE, 58)}{striped("a", [(242, 160), (284, 202), (320, 194), (344, 224)], 24, HIDE, -30)}
{at(338, 60, 26, ear("e2", -16, -22, 0, 7, 24, far(HIDE), INKY, .5) + shaded("head", "M-30 -8 C-28 -28 -6 -32 12 -24 C34 -16 60 -8 76 0 C84 8 82 22 70 24 C52 26 36 20 18 20 C2 28 -24 26 -30 10Z", *HIDE, f'<path d="M60 -12 C54 2 56 14 62 30 H96 V-12Z" fill="{INKY}"/>' + line("M-8 -26 C-10 -10 -12 6 -20 20 M4 -26 C4 -14 0 4 -8 24 M20 -22 L34 -14 M30 -17 L46 -9 M42 -13 L56 -4 M14 18 C20 10 26 4 34 2 M30 20 C34 14 40 9 46 8", 4, INKY)) + ear("e", -22, -20, -16, 8, 26, HIDE, INKY, .5) + look(16, -8, 4.800, "#24160f", INKY) + '<ellipse cx="74" cy="8" rx="4" ry="2.800" fill="#8a7f78" transform="rotate(30 74 8)"/>' + line("M76 18 C70 20 66 19 62 17", 2, "#8a7f78"), 1.0)}"""
save(__file__, ART)
