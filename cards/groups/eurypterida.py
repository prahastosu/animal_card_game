"""Jaekelopterus, a sea scorpion longer than a man, swimming with paddles and reaching with spiked claws."""
from _bug import *

claw_ = "M0 0 C-6 -18 2 -40 18 -52 L16 -40 L24 -36 L18 -28 L25 -22 L16 -12 L12 2Z"
half = legs([[(30, -66), (62, -84), (84, -62)], [(32, -50), (72, -54), (94, -26)], [(32, -38), (74, -26), (90, 6)]], 9, STONE) + shaded("pad", "M26 -34 C48 -28 64 -6 82 14 C104 24 120 48 112 72 C100 84 76 66 70 38 C56 22 34 4 22 -10Z", *STONE, line("M72 34 C84 40 98 54 104 68", 3)) \
    + legs([[(12, -86), (24, -124), (22, -140)]], 11, STONE) + at(18, -136, 6, f'<path d="{claw_}" fill="#a39982"/><path d="M0 2 C16 0 38 -14 40 -44 L32 -34 L28 -38 L24 -26 L16 -24 L14 -12Z" fill="#766d59"/>')
P = [(0, -40, 40), (0, 0, 44), (0, 50, 34), (0, 100, 20), (0, 142, 13)]
ART = f"""{sea(22)}{bubbles(410, 60)}{ground(tufts=())}{at(206, 172, 82, f'''{flip(half)}{shaded("fin", "M-9 132 C-34 150 -34 186 0 196 C34 186 34 150 9 132Z", *STONE, line("M0 140 V190", 3))}
{shaded("body", tube(*P), *STONE, line(" ".join(f"M-50 {y} q50 {12} 100 0" for y in range(-30, 150, 15)), 3.4, "#766d59"))}
{shaded("head", "M-38 -34 C-44 -66 -34 -96 0 -98 C34 -96 44 -66 38 -34 C20 -28 -20 -28 -38 -34Z", *STONE)}{facet(-24, -72, 8, 13, "#3b3529", 16)}{facet(24, -72, 8, 13, "#3b3529", -16)}''')}{fish("f", 414, 214, 10, .8)}"""
save(__file__, ART)
