"""Gallimimus: ostrich build, small toothless beak on a long neck, very long shins, feathered arms."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, body, eye, feathers, fuzz, leg, line

BODY = [(34, 176, 4), (70, 168, 7), (124, 156, 13), (178, 150, 26), (226, 152, 29), (262, 138, 19), (280, 108, 9), (284, 74, 7), (294, 46, 7)]
HEAD = "M-10 -10 C2 -24 24 -24 36 -14 C50 -10 64 -4 72 2 C74 6 70 9 64 9 C46 10 28 13 12 15 C-6 15 -14 2 -10 -10Z"
ART = f"""{ground()}
{leg("far", (212, 160), (232, 200), (206, 236), (226, 288), 20, far=True, s=.95)}
{feathers(286, 184, 70, 150, 7, 34, 7, ("#665d4b", "#70675a"))}{arm("arm2", (258, 152), (280, 184), (308, 196), 7, reach=10, nail=9, far=True)}
{feathers(38, 175, 148, 196, 6, 30, 6)}
{body("body", BODY, outline=fuzz(BODY[:6], 5)[:-1] + "Z " + fuzz(BODY[4:], 3))}
{leg("near", (188, 156), (208, 200), (168, 232), (176, 288), 25, s=1.05)}
{at(294, 42, 4, shaded("head", HEAD, *STONE, '<path d="M40 -20 L80 -10 V14 H46 C48 4 46 -6 40 -14Z" fill="#5f5747"/>') + line("M66 6 C50 7 38 9 26 10", 2.2, "#4a4336") + eye(20, -8, 6.5) + '<ellipse cx="56" cy="-3" rx="2.400" ry="1.300" fill="#2f2a1e"/>', .92)}
{feathers(262, 196, 62, 158, 9, 42, 8)}{arm("arm", (242, 158), (258, 196), (290, 214), 9, reach=11, nail=10)}"""
save(__file__, ART)
