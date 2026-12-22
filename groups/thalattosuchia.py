"""Metriorhynchus: a crocodile that moved out to sea, with smooth skin, flippers and a shark-like tail."""
from _reptile import *

BODY = [(60, 180, 7), (100, 196, 13), (150, 200, 25), (204, 190, 32), (252, 176, 27), (284, 164, 22)]
FLUKE = "M84 196 C60 188 40 194 10 236 C6 204 18 176 34 164 C32 144 22 130 14 118 C40 122 72 146 88 178Z"
SKULL = "M-24 -16 C-8 -30 14 -28 34 -20 C56 -12 86 -8 126 -6 C134 -4 136 4 130 8 C90 6 44 8 4 12 C-20 12 -34 -2 -24 -16Z"
JAW = "M-16 6 C20 6 80 4 124 7 C130 12 126 18 118 18 C76 20 26 24 -6 22 C-20 18 -24 10 -16 6Z"
ART = f"""{sea(30)}{bubbles(412, 92)}{fish("f1", 402, 262, 14, .75)}{fish("f2", 350, 286, 10, .6)}
{flipper("ff", 256, 192, 66, .7, STONE_FAR)}{flipper("hf", 158, 214, 76, .85, STONE_FAR)}
{shaded("fluke", FLUKE, "#a39982", "#857b67", "#665d4b")}{trunk("body", BODY, marks=stripe(BODY, .6, 14, MARK))}
{flipper("f", 236, 200, 112, .85)}{flipper("h", 134, 214, 130, 1.0)}
{at(294, 156, 10, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("head", SKULL, *STONE, '<path d="M-34 -40 H40 L130 -10 V-2 C80 -6 30 -12 -30 -4Z" fill="#776c57"/>') + fangs([(x, 7, 8) for x in range(48, 128, 10)], w=2.4) + fangs([(x, 8, -5) for x in range(53, 122, 10)], w=2.2) + eye(22, -9, 5.4) + '<ellipse cx="121" cy="-3" rx="3" ry="1.600" fill="#2f2a1e"/>')}"""
save(__file__, ART)
