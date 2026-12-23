"""Therizinosaurus: upright pot-bellied plant eater, small head, scythe claws as long as its arms."""
from _card import STONE, ground, save, shaded
from _theropod import INK, arm, at, body, claw, eye, feathers, fuzz, leg, line

BODY = [(66, 232, 6), (106, 218, 16), (146, 196, 36), (182, 168, 54), (216, 130, 40), (238, 92, 18), (246, 58, 11), (256, 36, 9)]
HEAD = "M-12 -12 C0 -26 24 -26 38 -16 C50 -12 62 -6 70 2 C73 8 69 13 62 12 C44 13 28 16 12 18 C-8 18 -16 4 -12 -12Z"
LEAF = '<path d="M0 0 C14 -16 36 -16 48 0 C36 16 14 16 0 0Z" fill="#b3aa99"/><path d="M0 0 H42" stroke="#857b67" stroke-width="2"/>'


def scythes(x, y, rot, size):
    return "".join(claw(x + dx, y + dy, rot + a, size * k, 6, f) for dx, dy, a, k, f in ((2, -5, -20, .9, "#4a4336"), (4, 0, 0, 1, "#3d3629"), (0, 5, 20, .88, INK)))


ART = f"""{ground()}
<path d="M448 40 C410 44 380 56 352 76" fill="none" stroke="#968d7b" stroke-width="7" stroke-linecap="round"/>{at(400, 48, 118, LEAF)}{at(372, 62, 96, LEAF, .9)}{at(420, 44, -110, LEAF, .8)}{at(354, 76, 150, LEAF)}{at(386, 54, -80, LEAF, .8)}
{leg("far", (206, 206), (228, 232), (212, 258), (230, 286), 27, far=True, s=1.35)}
{scythes(326, 128, 6, 88)}{arm("arm2", (238, 128), (280, 156), (326, 130), 13, 0, far=True)}
{feathers(70, 232, 130, 210, 8, 46, 9)}
{body("body", BODY, outline=fuzz(BODY, 8))}
{leg("near", (164, 200), (188, 234), (164, 258), (172, 286), 34, s=1.45)}
{at(254, 32, 4, shaded("head", HEAD, *STONE, '<path d="M46 -20 L80 -6 V16 H52 C54 4 52 -8 46 -20Z" fill="#5f5747"/>') + line("M64 9 C50 9 38 11 26 13", 2.4) + eye(20, -7, 5) + '<ellipse cx="58" cy="-1" rx="2.200" ry="1.400" fill="#c2b9a4"/>', .92)}
{scythes(300, 206, 20, 98)}{feathers(262, 192, 70, 140, 7, 44, 9)}{arm("arm", (214, 136), (244, 196), (300, 204), 17, 0)}"""
save(__file__, ART)
