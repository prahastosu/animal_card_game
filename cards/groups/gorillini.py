"""Silverback gorilla knuckle-walking: sagittal crest, huge arms, silver saddle."""
from _mammal import *

FUR = ("#5f5c62", "#34323a", "#1d1b21")
SKIN = fur("#4a464c")
BODY = [(92, 196, 40), (136, 174, 58), (196, 152, 66), (252, 132, 64), (284, 122, 48)]
HEAD = "M-40 -8 C-44 -44 -20 -72 10 -66 C30 -60 40 -42 46 -26 C58 -20 66 -6 68 10 C70 28 58 42 38 44 C14 48 -14 42 -28 28 C-38 18 -40 4 -40 -8Z"


def knuckle(x, y, tones):
    return at(x, y, 0, "".join(f'<path d="{tube((-4 + i * 9, -12, 7), (4 + i * 9, -3, 6), (-3 + i * 9, 5, 5))}" fill="{tones[1 + i % 2]}"/>' for i in range(4)))


ART = f"""{ground(**MEADOW)}
{paw("hf", [(140, 212), (164, 244), (156, 286)], 25, far(FUR), end=far(SKIN), size=1.200)}{shaded("af", tube((290, 150, 32), (326, 212, 24), (330, 278, 15)), *far(FUR))}{knuckle(330, 288, far(SKIN))}
{shaded("body", tube(*BODY), *FUR, '<path d="M84 140 C120 100 170 84 216 80 C224 120 196 170 150 196 C120 208 84 200 70 180Z" fill="#a5a4ab"/>' + line("M120 128 q-10 24 -4 50 M150 110 q-12 30 -4 62 M182 98 q-10 30 0 60", 3, "#8a8990"))}
{paw("h", [(110, 212), (142, 252), (122, 289)], 36, FUR, end=SKIN, size=1.150)}{shaded("a", tube((250, 154, 44), (270, 218, 31), (262, 280, 19)), *FUR)}{knuckle(262, 292, SKIN)}
{at(320, 104, 0, shaded("head", HEAD, *FUR, '<path d="M8 -32 C26 -40 46 -32 52 -20 C64 -8 72 10 66 28 C54 44 26 42 14 26 C4 10 0 -18 8 -32Z" fill="#5a555c"/>') + ear("e", -16, 2, -70, 8, 11, SKIN, "#6b656c") + line("M10 -24 Q26 -36 50 -22", 8, "#29272d") + look(24, -14, 4.800, "#7a4322", "#121115") + look(44, -13, 4.200, "#7a4322", "#121115") + '<path d="M32 4 C40 -4 56 -2 60 8 C58 16 38 18 32 4Z" fill="#29272d"/><ellipse cx="42" cy="8" rx="3" ry="2.400" fill="#0e0d10"/><ellipse cx="54" cy="8" rx="3" ry="2.400" fill="#0e0d10"/>' + line("M24 28 Q44 36 62 24", 2.800, "#1d1b21"), 1.02)}"""
save(__file__, ART)
