"""Arsinoitherium: built like a rhino, with two giant hollow horns side by side."""
from _mammal import *

BODY = [(70, 184, 34), (118, 170, 56), (182, 168, 62), (242, 162, 54), (282, 156, 42), (306, 156, 36)]
HEAD = "M-34 -26 C-24 -46 6 -48 32 -38 C56 -28 80 -10 88 10 C92 24 84 34 70 34 C46 36 24 40 0 38 C-28 34 -44 0 -34 -26Z"


def big(name, tones, bone):
    d = "M-24 10 C-20 -28 4 -66 44 -92 C42 -56 38 -24 24 14Z"
    return shaded(name, d, *tones, line("M-14 -6 Q2 4 24 0 M-6 -24 Q8 -14 28 -20 M4 -42 Q16 -34 32 -40", 2.400, bone))


ART = f"""{ground()}
{line("M46 170 C30 192 28 212 32 230", 5, "#766d59")}<path d="M27 224 L36 224 L42 250 L26 248Z" fill="#554d40"/>
{column("hf", (110, 208), (118, 250), (116, 287), 28, True)}{column("ff", (264, 200), (276, 248), (274, 287), 27, True)}
{trunk("body", BODY, marks=line("M140 122 q-14 42 4 86 M232 118 q-14 40 0 82 M288 124 q-12 32 0 62", 4, MARK), low=1.0)}
{column("h", (86, 210), (92, 254), (88, 291), 34)}{column("f", (236, 206), (246, 252), (242, 291), 33)}
{at(330, 152, 10, at(42, -26, 14, big("h2", ("#a79d88", "#968b75", "#776d5b"), "#665d4b"), .9) + claw(20, -38, -58, 18, 6, "#968b75") + shaded("head", HEAD, *STONE, '<path d="M44 34 C50 14 70 8 90 12 V40 H44Z" fill="#8c826c"/>') + ear("e", -20, -32, -36, 9, 24, STONE, "#8c826c", .5) + at(40, -22, 0, big("h1", HORN, "#968b75")) + shaded("skin", "M10 -20 C22 -32 58 -28 72 -6 C60 0 28 -4 10 -20Z", *STONE) + eye(16, -12, 5) + '<ellipse cx="80" cy="8" rx="4" ry="2.600" fill="#2f2a1e"/>' + line("M84 24 C70 24 58 24 46 27", 2.600), .98)}"""
save(__file__, ART)
