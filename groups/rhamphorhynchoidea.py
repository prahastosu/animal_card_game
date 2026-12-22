"""Rhamphorhynchus: long stiff tail with a diamond vane, forward-pointing teeth like a fish grab."""
from _pterosaur import *

BODY = [(74, 256, 2), (116, 240, 3), (160, 220, 5), (196, 202, 13), (232, 186, 18), (262, 170, 13), (284, 156, 10)]
SKULL = "M-16 -12 C-2 -22 18 -20 34 -12 C56 -6 80 -2 92 4 C78 8 60 8 44 8 C24 10 8 13 -4 13 C-18 10 -22 -4 -16 -12Z"
JAW = "M-10 6 C16 8 52 10 88 14 C70 20 34 22 0 18Z"
ART = f"""{membrane("far", (250, 172), (276, 130), (300, 96), (428, 30), (222, 190), (300, 150), 8, True)}
{shaded("vane", "M84 252 C66 240 44 242 22 266 C38 284 64 280 80 262Z", "#a39982", "#857b67", "#665d4b", line("M78 256 L34 266", 3))}
{line("M196 214 C186 232 178 240 164 250 M208 214 C202 236 194 246 184 258", 5, "#8c826c")}{claw(164, 250, 130, 10, 2.4)}{claw(184, 258, 126, 10, 2.4)}
{trunk("body", BODY)}{membrane("near", (236, 176), (212, 132), (196, 84), (22, 26), (190, 206), (150, 130), 10)}
{at(290, 148, 10, "".join(at(x, y, a, '<path d="M0 -2.600 L21 0 L0 2.600Z" fill="#e9e2d0" stroke="#8c826c" stroke-width="1"/>') for x, y, a in ((80, 3, 24), (68, 4, 34), (56, 5, 42), (44, 6, 50))) + at(0, 4, 16, "".join(at(x, y, a, '<path d="M0 -2.600 L21 0 L0 2.600Z" fill="#e9e2d0" stroke="#8c826c" stroke-width="1"/>') for x, y, a in ((78, 15, -22), (66, 15, -34), (54, 15, -44), (42, 15, -52))) + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b")) + shaded("head", SKULL, *STONE) + eye(16, -6, 6) + '<ellipse cx="50" cy="-2" rx="4" ry="1.600" fill="#2f2a1e"/>', 1.08)}"""
save(__file__, ART)
