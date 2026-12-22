"""Bullfrog launching off a lily pad, hind legs stretched out behind like springs."""
from _feather import swell
from _fish import *

GREEN = fur("#7f9a3c")
P = [(150, 196, 24), (188, 176, 36), (240, 146, 41), (288, 116, 34), (316, 102, 23)]


def webfoot(n, x, y, r, t):
    return at(x, y, r, shaded(n, "M0 -7 C16 -16 34 -24 54 -26 L48 -12 L62 -6 L52 3 L60 13 L44 14 L46 26 C28 22 12 14 0 7Z", *t, line("M4 -4 L50 -24 M6 -1 L60 -6 M6 2 L58 12 M4 5 L44 24", 2.6, t[2])))


ART = f"""{swell(250, "#8fc4c0")}{webfoot("ff", 60, 244, 158, far(GREEN))}{shaded("lf", tube((160, 184, 20), (112, 196, 15), (100, 214, 11), (62, 242, 7)), *far(GREEN))}{shaded("af", tube((272, 152, 13), (286, 182, 10), (268, 206, 7)), *far(GREEN))}{at(268, 206, 110, line("M0 0 L18 -10 M0 0 L22 0 M0 0 L18 10", 6, "#4f6124"))}
{trunk("body", P, GREEN, "#f3ecc4", spots([(182, 154, 6), (204, 146, 5), (226, 126, 6), (196, 176, 5), (222, 152, 6), (250, 112, 5), (252, 138, 5), (272, 100, 4)], "#4f6124"), low=1.0, deep=.48)}
{webfoot("fn", 76, 278, 160, GREEN)}{shaded("shin", tube((122, 232, 15), (100, 252, 14), (78, 278, 8)), *far(GREEN))}{shaded("thigh", tube((166, 200, 27), (140, 218, 22), (116, 236, 15)), *GREEN, line("M150 188 l8 26 M130 206 l8 22", 6, "#4f6124"))}
{shaded("arm", tube((248, 172, 18), (252, 204, 13), (230, 226, 9)), *GREEN)}{at(230, 226, 120, line("M0 0 L18 -14 M0 0 L25 -4 M0 0 L24 8 M0 0 L14 16", 7, "#7f9a3c"))}
{shaded("head", "M272 86 C292 66 326 66 346 84 C358 96 356 110 342 116 C318 130 286 130 270 118 C262 106 264 94 272 86Z", *GREEN, '<path d="M264 118 C290 122 326 114 358 98 V140 H260Z" fill="#f3ecc4"/>')}{line("M354 100 C330 116 300 122 276 116", 3.4, "#3f4f1c")}{shaded("bump", tube((300, 76, 13), (306, 70, 14)), *GREEN)}{look(307, 70, 10, "#f0c03c", "#3f4f1c")}<circle cx="276" cy="104" r="9" fill="#b0884c" stroke="#5f6e2c" stroke-width="3"/>
{at(400, 60, 0, '<path d="M-20 0 H22" stroke="#3f7ac0" stroke-width="6" stroke-linecap="round"/><path d="M4 -2 L-8 -26 L12 -4Z M10 -2 L18 -28 L18 -2Z" fill="#cfe4f0"/><circle cx="26" r="6" fill="#26508a"/>')}
{at(96, 300, 0, '<ellipse rx="76" ry="16" fill="#5a9a4c"/><path d="M0 0 L70 -12 M0 0 L-60 -8 M0 0 L20 14" stroke="#3f7a38" stroke-width="3"/>')}{at(360, 290, 0, '<ellipse rx="62" ry="14" fill="#5a9a4c"/><path d="M0 0 L-58 -8 M0 0 L46 -8" stroke="#3f7a38" stroke-width="3"/>')}{line("M210 278 h60 M190 312 h70 M400 320 h36", 3, "#c4e4e0")}<g fill="#8fc4c0"><circle cx="40" cy="222" r="4"/><circle cx="26" cy="246" r="3"/><circle cx="110" cy="206" r="0"/></g>"""
save(__file__, ART)
