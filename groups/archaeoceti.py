"""Ambulocetus, the walking whale, slipping off the bank: long jaws, webbed feet, strong tail."""
from _mammal import *

BODY = [(116, 188, 24), (158, 180, 38), (214, 188, 43), (264, 204, 36), (300, 218, 27)]
TAIL = [(124, 184, 20), (78, 188, 14), (40, 212, 10), (12, 246, 5)]
wave = lambda y, c, o=0, x=210: f'<path d="M{x} {y} ' + " ".join(f"q28 {-8 if (i + o) % 2 else 8} 56 0" for i in range(5)) + f' V340 H{x + 32}Z" fill="{c}"/>'
web = lambda x, y, rot, t: at(x, y, rot, shaded(f"w{x}", "M-10 -8 C8 -14 28 -20 48 -18 L42 -8 L54 -2 L44 4 L50 14 C28 14 6 14 -10 8Z", *t, line("M2 -4 L38 -14 M4 0 L44 -2 M2 4 L38 10", 2.200, t[2])))
ART = f"""{wave(236, "#dedad2")}{shaded("bank", "M-10 262 C60 250 150 252 200 262 C240 272 262 300 280 350 H-10Z", "#c2baab", "#a69e8d", "#857c6a", line("M40 290 h50 M130 300 h60", 3, "#8c826c"))}
{tailed("tail", TAIL)}
{shaded("hf", tube((162, 200, 20), (186, 230, 13), (172, 250, 10)), *STONE_FAR)}{web(178, 254, 6, STONE_FAR)}
{trunk("body", BODY, low=1.0)}
{shaded("h", tube((136, 196, 32), (152, 234, 20), (120, 252, 13)), *STONE)}{web(122, 260, 4, STONE)}
{shaded("a", tube((254, 212, 24), (270, 244, 16), (250, 262, 11)), *STONE)}{web(254, 268, 14, STONE)}
{at(322, 208, 4, shaded("jaw", "M-20 10 C8 16 50 18 100 16 C108 20 104 28 94 28 C54 34 10 34 -20 26Z", *STONE_FAR) + fangs([(30, 17, -6), (44, 18, -6), (58, 18, -6), (72, 18, -6), (88, 18, -8)]) + shaded("head", "M-36 -10 C-34 -34 -6 -40 12 -30 C34 -20 66 -10 98 -6 C110 -2 110 10 100 14 C66 16 30 14 4 18 C-22 24 -38 10 -36 -10Z", *STONE) + fangs([(36, 14, 7), (52, 14, 7), (66, 14, 7), (80, 14, 7), (95, 12, 9)]) + eye(12, -19, 4.800) + '<ellipse cx="88" cy="-5" rx="4" ry="2.400" fill="#2f2a1e"/>' + '<ellipse cx="-18" cy="-6" rx="4" ry="7" fill="#776c57"/>')}
{wave(264, "#cfcabf", 1, 238)}{line("M330 286 h50 M380 304 h46 M310 314 h40", 3, "#ece8e0")}"""
save(__file__, ART)
