"""Mosasaurus lunging after an ammonite: snake-like sea lizard, four flippers, shark-like tail, big open jaws."""
from _reptile import *

BODY = [(58, 204, 6), (92, 222, 13), (140, 224, 26), (196, 204, 37), (250, 178, 33), (292, 154, 25), (314, 142, 22)]
FLUKE = "M84 226 C66 224 52 236 26 262 C24 240 32 222 44 208 C34 188 16 176 6 150 C36 160 66 182 90 206Z"
SKULL = "M-20 -18 C0 -30 26 -26 46 -20 C70 -14 92 -6 104 2 C108 8 104 12 96 12 C68 10 42 12 18 16 C-6 20 -26 0 -20 -18Z"
JAW = "M-10 0 C16 -4 58 -2 92 0 C98 4 94 12 84 14 C56 18 18 18 -8 14Z"
SHELL = '<path d="M-2 14 C10 22 26 18 40 26 M0 18 C10 28 22 28 32 38 M-2 20 C4 30 12 34 18 44" fill="none" stroke="#8c826c" stroke-width="4" stroke-linecap="round"/><circle r="22" fill="#776d5b"/><circle r="19" fill="#b7ad9b"/><path d="M0 0 m-3 0 a4 4 0 1 1 6 4 a9 9 0 1 1 -14 -8 a14 14 0 0 1 24 8" fill="none" stroke="#776d5b" stroke-width="3.500" stroke-linecap="round"/>'


ART = f"""{sea()}{bubbles(330, 74)}
{flipper("ff", 270, 196, 72, .95, STONE_FAR)}{flipper("hf", 160, 236, 92, .7, STONE_FAR)}
{shaded("fluke", FLUKE, "#a39982", "#776c57", "#665d4b", line("M78 216 C56 206 36 186 18 164 M76 220 C58 224 44 236 34 250", 2.4))}
{trunk("body", BODY, marks='<path d="M40 190 L100 200 L190 160 L300 110 L330 140 C300 150 280 170 250 184 C210 200 170 214 130 218 C100 220 70 214 50 206Z" fill="#776c57"/>')}
{flipper("f", 240, 200, 112, 1.1, STONE)}{flipper("h", 134, 236, 124, .8, STONE)}
<path d="M306 126 L362 116 Q332 142 352 172 L316 168Z" fill="#4a4336"/><path d="M322 158 C330 150 338 152 344 162 L352 172 L334 170Z" fill="#8c7f72"/>
{at(314, 158, 20, teeth(88, 1, 30, 0, 8, -9) + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b"))}
{at(316, 134, -16, teeth(96, 11, 34, 13, 8, 10) + shaded("head", SKULL, *STONE, '<path d="M-26 -40 H50 C76 -20 96 -10 110 0 C70 -6 20 -14 -24 -4Z" fill="#776c57"/>') + eye(28, -6, 5) + '<ellipse cx="80" cy="-3" rx="4" ry="1.600" fill="#2f2a1e"/>')}
{at(404, 212, -20, SHELL, .95)}"""
save(__file__, ART)
