"""Torvosaurus prowling head-down: long low skull, short arms built like clubs with big claws."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, body, eye, leg, line, teeth

BODY = [(6, 60, 2), (54, 86, 11), (110, 112, 21), (166, 134, 32), (222, 152, 38), (272, 166, 34), (304, 176, 25), (324, 182, 22)]
HEAD = "M-16 -20 C8 -30 36 -28 60 -21 C82 -16 98 -9 104 0 C106 8 102 13 95 13 C66 13 40 15 18 20 C-6 24 -20 6 -16 -20Z"
JAW = "M0 16 C28 21 64 17 94 14 C94 22 84 28 68 30 C44 34 14 36 2 28Z"
saddle = '<path d="M0 40 L110 88 C160 104 220 112 300 148 L330 160 C300 168 270 156 240 150 C200 144 180 128 140 126 C100 122 60 96 0 66Z" fill="#776c57"/>'

ART = f"""{ground()}
{leg("far", (208, 166), (238, 212), (212, 250), (236, 287), 26, far=True)}
{body("body", BODY, saddle)}
{leg("near", (174, 148), (196, 206), (156, 246), (170, 287), 32)}
{at(326, 178, 10, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(95, 12, 36, 15, 10, 8) + shaded("head", HEAD, *STONE, '<path d="M-20 -34 H60 C80 -22 96 -14 106 -4 C80 -10 40 -14 -20 -6Z" fill="#776c57"/>') + line("M95 12 C74 13 52 14 32 17") + line("M44 -10 C52 -6 58 -2 62 4") + eye(28, -9) + '<ellipse cx="95" cy="0" rx="3" ry="2" fill="#2f2a1e"/>', 1.04)}
{arm("arm", (266, 192), (262, 220), (286, 236), 13, 3, rot=35, reach=13, nail=17, spread=20)}"""
save(__file__, ART)
