"""Carnotaurus: bull horns over the eyes, short deep face, useless little arms."""
from _card import STONE, STONE_FAR, ground, save, shaded
from _theropod import arm, at, body, eye, leg, line, spots, teeth

BODY = [(6, 158, 2), (60, 152, 11), (118, 146, 20), (172, 144, 28), (224, 148, 33), (270, 138, 29), (302, 112, 23), (326, 88, 20)]
HEAD = "M-16 -16 C-4 -36 18 -42 40 -38 C58 -34 72 -18 76 -2 C78 10 74 18 66 18 C46 18 30 18 16 24 C-6 28 -18 8 -16 -16Z"
JAW = "M2 18 C24 24 46 22 66 19 C68 27 60 34 46 36 C26 38 8 36 2 18Z"
HORN = "M14 -34 C12 -48 20 -60 36 -66 C32 -54 36 -44 38 -34Z"

ART = f"""{ground()}
{leg("far", (206, 156), (238, 200), (222, 244), (254, 287), 24, far=True)}
{body("body", BODY, spots([(70, 144, 4), (94, 146, 5), (112, 138, 4), (136, 140, 6), (160, 128, 5), (150, 152, 4), (240, 130, 6), (262, 122, 5), (256, 144, 5), (228, 146, 5), (282, 108, 6), (282, 130, 4), (300, 98, 5)], "#c9c0ac"))}
{leg("near", (178, 150), (200, 202), (162, 240), (170, 287), 28)}
{at(330, 84, 6, at(20, 3, 6, shaded("horn2", HORN, *STONE_FAR)) + shaded("horn", HORN, "#a39982", "#776c57", "#5f5747") + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(66, 17, 28, 20, 7, 6) + shaded("head", HEAD, *STONE) + line("M67 17 C50 18 36 18 22 22") + line("M50 -24 C56 -16 60 -8 60 0 M40 -4 C44 2 44 8 40 12") + eye(26, -14, 5.4) + '<ellipse cx="69" cy="-4" rx="2.600" ry="2" fill="#2f2a1e"/>', .98)}
{arm("arm", (286, 146), (290, 158), (300, 162), 6, 4, rot=40, reach=4, nail=3, spread=18)}"""
save(__file__, ART)
