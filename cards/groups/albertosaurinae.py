"""Gorgosaurus at full sprint: long lean legs, light build, tiny two-fingered arms."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, bands, body, eye, leg, line, teeth

BODY = [(6, 100, 2), (60, 114, 10), (120, 126, 18), (174, 134, 28), (226, 138, 32), (274, 130, 26), (304, 114, 20), (322, 104, 18)]
HEAD = "M-16 -20 C2 -32 28 -31 50 -25 C72 -21 92 -13 100 -3 C104 5 101 12 94 13 C68 14 42 15 22 18 C0 24 -18 8 -16 -20Z"
JAW = "M0 15 C28 21 64 17 94 14 C94 23 84 28 70 30 C46 34 14 35 0 27Z"
dust = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6}"/>' for x, y, r in ((60, 294, 15), (84, 286, 10), (40, 284, 9), (106, 296, 11)))
ART = f"""{ground()}<g fill="#d5cfc3">{dust}</g>
{leg("far", (202, 148), (194, 206), (138, 216), (98, 250), 24, far=True, rot=62)}
{arm("arm2", (282, 152), (288, 168), (300, 170), 6, 2, reach=5, nail=5, far=True)}
{body("body", BODY, bands([(38, 98, 18, 6), (64, 102, 22, 7), (92, 106, 24, 7), (120, 108, 26, 8), (150, 108, 28, 8), (236, 106, 34, 9), (264, 104, 32, 8), (290, 98, 26, 7)]))}
{leg("near", (188, 142), (242, 178), (232, 230), (284, 284), 29)}
{at(322, 98, 4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(94, 12, 36, 15, 9, 8) + shaded("head", HEAD, *STONE) + line("M94 12 C72 13 50 14 30 17") + line("M46 -10 C54 -6 58 0 58 6") + '<path d="M28 -27 C32 -36 42 -34 44 -25Z" fill="#776c57"/>' + eye(28, -13) + '<ellipse cx="94" cy="-3" rx="3" ry="2" fill="#2f2a1e"/>', 1)}
{arm("arm", (272, 154), (274, 172), (288, 178), 7, 2, reach=6, nail=6)}"""
save(__file__, ART)
