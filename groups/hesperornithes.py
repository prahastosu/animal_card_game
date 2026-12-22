"""Hesperornis diving after fish: long toothed beak, big lobed feet set far back, almost no wings."""
from _bird import *

BODY = [(44, 236, 6), (92, 220, 22), (150, 198, 37), (210, 178, 36), (258, 158, 21), (292, 130, 12), (318, 112, 12)]
HEAD = "M-16 -12 C-6 -26 16 -26 28 -18 C52 -14 82 -8 104 0 C108 4 106 8 100 8 C74 8 48 11 26 16 C6 20 -24 8 -16 -12Z"
JAW = "M4 15 C32 15 66 13 96 13 C94 19 80 20 64 21 C42 24 18 25 4 21Z"
FISH = "M-30 0 C-14 -14 14 -14 28 0 L42 -11 C38 -4 38 4 42 11 L28 0 C14 14 -14 14 -30 0Z"


def paddle(x, y, rot, s, tones):
    return at(x, y, rot, "".join(at(0, 0, a, f'<path d="M0 -3 C16 -12 38 -11 50 0 C38 11 16 12 0 3Z" fill="{c}"/>' + line("M4 0 H42", 1.8, tones[2])) for a, c in ((-30, tones[2]), (0, tones[1]), (28, tones[0]))), s)


def fish(name, x, y, rot, s):
    return at(x, y, rot, shaded(name, FISH, "#d9d4ca", "#b7ad9b", "#8c826c") + '<circle cx="-20" cy="-2" r="2.200" fill="#2f2a1e"/>', s)


ART = f"""<path d="M0 34 Q28 24 56 34 T112 34 T168 34 T224 34 T280 34 T336 34 T392 34 T448 34 V333 H0Z" fill="#dedad2"/>
<path d="M0 34 Q28 24 56 34 T112 34 T168 34 T224 34 T280 34 T336 34 T392 34 T448 34" fill="none" stroke="#f9f8f5" stroke-width="5"/>
<g fill="none" stroke="#f9f8f5" stroke-width="3"><circle cx="352" cy="62" r="6"/><circle cx="366" cy="48" r="4"/><circle cx="342" cy="76" r="3"/></g>
{fish("f2", 330, 238, 162, .9)}{fish("f3", 384, 276, 170, .75)}{fish("f4", 282, 284, 166, .7)}
<path d="{tube((112, 206, 16), (92, 172, 8), (64, 156, 5))}" fill="{STONE_FAR[1]}"/>{paddle(64, 156, 206, 1, STONE_FAR)}
{feathers(52, 234, 140, 196, 6, 34, 9)}
{shaded("body", tube(*BODY), *STONE, f'<path d="M30 200 L150 150 L260 120 L300 100 L330 100 C306 130 290 156 262 166 C220 180 170 190 120 214 C90 228 60 238 30 246Z" fill="#776c57"/><path d="{tube((70, 252, 8), (150, 238, 20), (220, 214, 22), (272, 176, 12), (320, 132, 6))}" fill="{CREAM}"/>')}
<path d="M204 182 C190 176 160 190 150 206 C170 214 198 206 208 194Z" fill="#665d4b"/>
{shaded("leg", tube((116, 222, 20), (100, 260, 10), (66, 272, 6)), *STONE)}{paddle(66, 272, 172, 1.15, STONE)}
{at(320, 106, 12, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(98, 7, 34, 12, 14, 5) + shaded("head", HEAD, *STONE, '<path d="M-24 -30 H50 C70 -16 90 -10 108 -2 C80 -4 40 -6 -20 -2Z" fill="#776c57"/>') + line("M100 7 C74 8 50 11 28 14", 2.2) + eye(16, -6, 5.6, False) + '<ellipse cx="52" cy="-5" rx="3.500" ry="1.300" fill="#2f2a1e"/>')}"""
save(__file__, ART)
