"""Liopleurodon: short neck, enormous crocodile jaws, body driven by four big flippers."""
from _reptile import *

BODY = [(14, 196, 3), (44, 196, 9), (84, 194, 26), (138, 186, 43), (196, 176, 44), (238, 166, 34), (266, 160, 28)]
SKULL = "M-28 -20 C-8 -36 22 -34 48 -26 C82 -18 120 -14 134 -4 C138 4 132 10 122 9 C84 6 40 10 0 16 C-24 14 -38 -4 -28 -20Z"
JAW = "M-20 4 C16 2 70 2 118 2 C128 6 124 16 112 18 C70 24 14 26 -14 20 C-24 16 -26 8 -20 4Z"
ART = f"""{sea(30)}{bubbles(300, 72)}
{flipper("ff", 216, 194, 54, 1.25, STONE_FAR)}{flipper("hf", 100, 206, 84, 1.05, STONE_FAR)}
{trunk("body", BODY, marks='<path d="M0 170 H60 L140 130 H280 V150 C240 146 210 160 170 164 C130 168 90 180 0 194Z" fill="#776c57"/><path d="M120 160 q12 14 26 2 M176 156 q12 14 26 0" fill="none" stroke="#776c57" stroke-width="8"/>')}
{flipper("f", 184, 200, 96, 1.5)}{flipper("h", 76, 208, 122, 1.2)}
<path d="M256 150 L352 128 Q306 158 344 192 L276 186Z" fill="#4a4336"/>
{at(272, 172, 22, teeth(112, 3, 30, 3, 9, -12) + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b"))}
{at(274, 146, -8, teeth(126, 8, 34, 11, 10, 13) + shaded("head", SKULL, *STONE, '<path d="M-40 -50 H50 L140 -10 C90 -14 40 -20 -30 -6Z" fill="#776c57"/>') + eye(28, -12, 5.4) + '<ellipse cx="84" cy="-10" rx="4" ry="1.800" fill="#2f2a1e"/>')}"""
save(__file__, ART)
