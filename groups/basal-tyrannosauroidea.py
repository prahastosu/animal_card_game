"""Guanlong: tall hollow crest over the snout, shaggy coat, long three-fingered arms."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, body, eye, feathers, fuzz, leg, line, spots, teeth

BODY = [(30, 137, 4), (62, 142, 9), (120, 150, 14), (174, 156, 24), (224, 160, 28), (268, 148, 23), (298, 122, 15), (316, 98, 13)]
HEAD = "M-14 -14 C2 -26 24 -26 44 -20 C66 -15 88 -9 97 -2 C102 4 99 10 92 11 C68 12 42 14 20 17 C-2 21 -16 8 -14 -14Z"
CREST = "M18 -20 C10 -34 6 -48 2 -58 C26 -62 62 -56 78 -40 C88 -30 90 -18 92 -6 C66 -16 42 -20 18 -20Z"
JAW = "M0 14 C26 19 60 15 90 12 C90 19 80 23 66 25 C44 28 14 30 2 25Z"
ART = f"""{ground()}
{leg("far", (212, 168), (238, 208), (218, 248), (242, 287), 21, far=True)}
{arm("arm2", (278, 166), (296, 192), (324, 190), 8, reach=10, nail=9, far=True)}
{feathers(34, 138, 158, 214, 7, 30, 6)}
{body("body", BODY, spots([(88, 136, 5), (112, 138, 6), (138, 142, 6), (190, 138, 7), (214, 142, 7), (240, 134, 7), (262, 130, 6), (230, 158, 5), (206, 156, 5), (284, 118, 5)]), fuzz(BODY, 7))}
{leg("near", (184, 164), (206, 210), (172, 246), (186, 287), 26)}
{at(316, 92, 4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("crest", CREST, "#a39982", "#857b67", "#665d4b", line("M30 -24 C26 -36 24 -44 22 -52 M48 -22 C46 -34 46 -42 44 -50 M66 -18 C66 -28 66 -34 64 -42", 3)) + teeth(91, 10, 38, 13, 9, 5) + shaded("head", HEAD, *STONE) + line("M92 10 C70 11 46 13 28 15") + eye(26, -10) + '<ellipse cx="88" cy="-1" rx="2.600" ry="1.600" fill="#2f2a1e"/>', 1)}
{feathers(270, 200, 60, 125, 6, 26, 6)}{arm("arm", (268, 172), (268, 204), (300, 214), 10, reach=12, nail=11)}"""
save(__file__, ART)
