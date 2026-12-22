"""Allosaurus striking: jaws wide open, brow horns in front of the eyes, strong three-clawed arms."""
from _card import STONE, STONE_FAR, ground, save, shaded
from _theropod import arm, at, bands, body, eye, leg, line, teeth

BODY = [(6, 222, 2), (54, 210, 10), (108, 192, 20), (160, 172, 31), (212, 152, 38), (258, 128, 32), (290, 104, 23), (308, 88, 20)]
SKULL = "M-14 -20 C6 -30 24 -30 34 -27 C38 -38 46 -38 48 -26 C68 -23 88 -17 97 -8 C103 0 101 9 95 12 C72 12 46 12 24 14 C8 18 -4 18 -12 12Z"
JAW = "M-6 -4 C14 -8 60 -9 86 -10 C94 -8 92 2 82 6 C58 12 20 18 -4 14Z"
ART = f"""{ground()}
{leg("far", (206, 172), (242, 208), (224, 250), (254, 287), 27, far=True)}
{arm("arm2", (272, 158), (296, 182), (326, 178), 11, reach=11, nail=13, rot=10, far=True)}
{body("body", BODY, bands([(46, 200, 22, 7), (76, 192, 28, 8), (106, 178, 32, 9), (138, 162, 34, 9), (208, 116, 40, 10), (238, 104, 38, 10), (266, 92, 32, 9)]))}
{leg("near", (166, 176), (194, 220), (150, 250), (156, 287), 32)}
<path d="M304 84 L392 48 L372 92 L382 136 L318 122Z" fill="#4a4336"/><path d="M322 96 C340 92 360 98 378 112 C364 122 340 120 326 112Z" fill="#8c7f72"/>
{at(310, 104, 30, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(84, -9, 28, -8, 9, -8), 1)}
{at(310, 76, -24, teeth(94, 11, 34, 12, 9, 10) + shaded("head", SKULL, *STONE) + line("M52 -12 C60 -8 64 -2 64 4") + line("M12 -4 C18 0 20 6 18 10") + eye(30, -13) + '<ellipse cx="91" cy="-3" rx="3" ry="2" fill="#2f2a1e"/>', 1.06)}
{arm("arm", (254, 166), (268, 198), (302, 202), 13, reach=13, nail=16, rot=15)}"""
save(__file__, ART)
