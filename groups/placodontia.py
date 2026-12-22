"""Placodus: a barrel-bodied diver plucking shellfish with peg teeth that stick out in front."""
from _reptile import *

BODY = [(6, 196, 3), (52, 214, 10), (100, 218, 18), (150, 212, 36), (212, 206, 44), (264, 202, 34), (296, 194, 25), (312, 190, 23)]
HEAD = "M-24 -20 C-10 -36 16 -38 34 -28 C52 -22 66 -10 68 2 C68 10 60 13 50 13 C32 15 12 20 -6 18 C-26 14 -32 -6 -24 -20Z"
JAW = "M-14 10 C10 16 34 16 58 14 C66 20 62 28 52 30 C30 32 4 32 -14 24Z"


def clam(x, y, r, s=1.0):
    return at(x, y, r, '<path d="M-16 0 C-14 -18 14 -18 16 0Z" fill="#cfc8ba"/><path d="M-16 0 C-10 8 10 8 16 0Z" fill="#8c826c"/><path d="M0 0 V-13 M0 0 L-9 -10 M0 0 L9 -10" stroke="#8c826c" stroke-width="2"/>', s)


ART = f"""{sea(34)}<path d="M0 300 C90 288 220 292 300 290 C360 288 410 292 448 290 V333 H0Z" fill="#a69e8d"/><path d="M0 300 C90 288 220 292 300 290 C360 288 410 292 448 290 V300 C380 298 300 300 220 302 C140 304 60 302 0 310Z" fill="#c2baab"/>
{clam(400, 290, -8)}{clam(424, 296, 14, .8)}{clam(366, 296, 6, .8)}{clam(60, 300, 0, .8)}
{limb("hf", [(168, 236), (198, 256), (182, 278)], 17, STONE_FAR, 5, 30, 13, 14)}{limb("af", [(262, 224), (288, 246), (280, 274)], 17, STONE_FAR, 5, 30, 13, 14)}
{"".join(at(x, y, a, '<path d="M-6 -7 L8 0 L-6 7Z" fill="#776c57"/>') for x, y, a in back(BODY, 6, 62, 4))}{trunk("body", BODY, marks=rings(BODY, 8, 3, MARK, 6, 60, 1.1, .2))}
{limb("h", [(136, 234), (170, 260), (146, 286)], 22, STONE, 5, 24, 15, 14)}{limb("a", [(236, 230), (266, 258), (250, 286)], 21, STONE, 5, 24, 15, 14)}
{at(322, 184, 24, fangs([(48, 27, -10), (55, 25, -10), (61, 21, -10)], w=3.4) + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + fangs([(62, 9, 13), (55, 11, 12), (47, 12, 11)], w=3.6) + shaded("head", HEAD, *STONE) + eye(26, -13, 5.600) + '<ellipse cx="54" cy="-8" rx="3" ry="2" fill="#2f2a1e"/>', 1.12)}"""
save(__file__, ART)
