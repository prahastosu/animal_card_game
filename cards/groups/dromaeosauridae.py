"""Velociraptor leaping feet first: raised sickle claws, feathered arms spread, stiff fan-tipped tail."""
from _card import STONE, STONE_FAR, ground, save, shaded, tube
from _theropod import INK, arm, at, body, claw, eye, feathers, fuzz, leg, line, teeth

BODY = [(50, 214, 4), (92, 194, 6), (136, 172, 11), (178, 148, 23), (216, 124, 24), (246, 98, 15), (262, 72, 10), (278, 56, 10)]
HEAD = "M-12 -12 C2 -23 22 -22 38 -16 C50 -8 70 -12 92 -5 C98 -1 97 6 90 8 C66 10 42 12 18 15 C-4 17 -14 4 -12 -12Z"
JAW = "M0 13 C24 17 58 12 86 9 C86 16 76 20 62 22 C42 25 14 28 2 23Z"
ART = f"""{ground()}<ellipse cx="216" cy="306" rx="86" ry="7" fill="#8c826c"/>
{leg("far", (208, 150), (270, 160), (290, 196), (338, 190), 17, far=True, rot=-24, s=.95)}{claw(338, 186, -78, 24, 5, "#4a4336")}
{feathers(262, 122, 58, -8, 9, 92, 13, ("#665d4b", "#70675a"), taper=.25)}{arm("arm2", (240, 116), (274, 124), (316, 106), 8, rot=0, far=True)}
{feathers(56, 212, 118, 196, 9, 48, 10)}
{body("body", BODY, "".join(f'<path d="M{x} {y} l12 5 l-9 11Z" fill="#776c57"/>' for x, y in ((104, 178), (124, 168), (146, 154), (168, 136), (190, 120), (212, 106), (232, 90))), fuzz(BODY, 5))}
{leg("near", (184, 156), (240, 182), (236, 230), (288, 246), 23, rot=-22, s=1.1)}{claw(287, 241, -80, 30, 6, INK)}
{at(276, 50, 4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(88, 7, 34, 12, 11, 5) + shaded("head", HEAD, *STONE, line("M-8 -4 C10 -12 34 -8 54 -2", 7, "#776c57")) + line("M90 8 C66 10 44 11 28 13") + eye(24, -8, 5.4) + '<ellipse cx="84" cy="-2" rx="2.400" ry="1.500" fill="#2f2a1e"/>', .9)}
{feathers(196, 108, 236, 168, 11, 104, 15, taper=.3)}{feathers(200, 108, 240, 172, 9, 58, 13, ("#a39982", "#b3a992"))}{arm("arm", (222, 126), (196, 106), (168, 66), 10, rot=-110)}"""
save(__file__, ART)
