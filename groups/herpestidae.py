"""Meerkat on lookout duty: bolt upright on its mound, tail as a prop, another sentry behind."""
from _mammal import *

FUR = fur("#cda570")
PALE = "#f3e2c4"
DUSK = "#5a4030"


def sentry(k, tones, x, y, s):
    head = (ear(k + "e", -18, 2, -66, 6, 9, fur("#5a4030"), None) + shaded(k + "head", "M-24 -8 C-22 -28 0 -32 14 -24 C26 -18 40 -8 48 0 C50 8 42 12 32 12 C14 20 -10 20 -20 10 C-26 4 -26 -2 -24 -8Z", *tones, f'<path d="M10 2 C22 -4 40 -2 54 4 V26 H0Z" fill="{PALE}"/>')
            + '<ellipse cx="13" cy="-10" rx="10" ry="8" fill="#4a3424" transform="rotate(20 13 -10)"/>' + look(14, -10, 4.200, "#6b3f1c", "#1c120b") + nose(47, 0, 4.500, "#2a1a12") + line("M43 8 C36 11 30 10 24 8", 2, DUSK))
    return at(x, y, 0, tailed(k + "tail", [(-22, -16, 9), (-54, -4, 7), (-84, -2, 5), (-104, -10, 3)], tones, '<path d="M-120 -30 H-88 V20 H-120Z" fill="#4a3424"/>')
              + paw(k + "f2", [(12, -30), (24, -12), (14, -7)], 15, far(tones), claws=DUSK)
              + shaded(k + "body", tube((-4, -30, 27), (-2, -74, 30), (4, -118, 25), (10, -150, 18)), *tones, f'<path d="M8 -150 C28 -120 26 -60 14 -10 H50 V-150Z" fill="{PALE}"/>' + line("M-34 -66 q14 6 26 2 M-32 -84 q14 6 26 2 M-28 -102 q14 6 24 2 M-34 -48 q14 6 26 2", 3.500, "#a37a48"))
              + shaded(k + "a2", tube((16, -128, 9), (32, -100, 6), (28, -78, 5)), *far(tones)) + shaded(k + "a", tube((0, -128, 12), (14, -98, 8), (22, -74, 6)), *tones) + claw(21, -72, 80, 9, 2, DUSK) + claw(25, -73, 64, 9, 2, DUSK) + claw(30, -74, 60, 8, 2, DUSK)
              + paw(k + "f", [(-8, -34), (12, -16), (-4, -7)], 24, tones, claws=DUSK) + at(18, -168, 0, head), s)


ART = f"""{ground(**SAND)}{shaded("mound", "M110 350 C130 290 180 262 236 262 C300 262 340 292 356 350Z", "#ecd29a", "#d9b577", "#a9824c")}<ellipse cx="258" cy="306" rx="24" ry="14" fill="#6b4a2c"/>
{sentry("b", far(fur("#cda570")), 372, 306, .66)}{sentry("m", FUR, 214, 268, 1.16)}"""
save(__file__, ART)
