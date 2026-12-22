"""Australovenator lashing out: long powerful arms, giant sickle claws on the hands, slim snout."""
from _card import STONE, ground, save, shaded
from _theropod import INK, arm, at, bands, body, claw, eye, leg, line, teeth

BODY = [(6, 238, 1.5), (58, 226, 6), (112, 206, 13), (160, 180, 23), (204, 148, 28), (240, 114, 22), (260, 82, 13), (276, 58, 12)]
HEAD = "M-12 -13 C4 -24 26 -23 44 -18 C66 -14 88 -8 98 -1 C103 4 100 10 93 10 C68 11 42 13 20 16 C-2 19 -14 6 -12 -13Z"
JAW = "M0 14 C26 18 60 14 90 11 C90 18 80 22 66 24 C44 27 14 29 2 24Z"


def slash(name, shoulder, elbow, wrist, rot, w, far):
    x, y = wrist
    return (claw(x - 5, y, rot + 6, 54, 6, INK) + claw(x - 5, y - 1, rot - 20, 60, 6.5, INK)
            + arm(name, shoulder, elbow, wrist, w, 1, rot=rot + 34, reach=12, nail=14, far=far))


ART = f"""{ground()}
{leg("far", (204, 172), (240, 204), (224, 248), (258, 287), 23, far=True)}
{slash("arm2", (250, 132), (290, 138), (334, 124), -14, 10, True)}
{body("body", BODY, bands([(58, 220, 10, 6), (86, 210, 14, 6), (112, 194, 18, 7), (138, 174, 22, 7), (164, 152, 24, 8), (188, 128, 26, 8), (212, 106, 22, 7), (234, 82, 16, 6)]))}
{leg("near", (164, 184), (194, 224), (148, 250), (152, 287), 27)}
{at(276, 54, 2, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(92, 9, 36, 13, 10, 5) + shaded("head", HEAD, *STONE, line("M-8 -2 C14 -8 46 -7 76 0", 5, "#776c57")) + line("M93 9 C70 10 46 12 28 14") + eye(26, -9) + '<ellipse cx="88" cy="-1" rx="2.600" ry="1.600" fill="#2f2a1e"/>', .92)}
{slash("arm", (234, 142), (256, 188), (302, 194), 8, 13, False)}"""
save(__file__, ART)
