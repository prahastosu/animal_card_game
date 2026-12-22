"""Adélie penguins: one tobogganing on its belly, one watching; black heads with white eye rings."""
from _feather import *


def head(n):
    return bill(n + "b", 22, 2, 2, 24, 14, fur("#8a4a34")) + shaded(n + "h", "M-28 6 C-30 -20 -8 -30 10 -26 C26 -20 32 -4 26 10 C14 22 -26 24 -28 6Z", *INKS) + '<circle cx="9" cy="-6" r="8.500" fill="#ffffff"/><circle cx="10" cy="-6" r="4.500" fill="#17130d"/><circle cx="12" cy="-8" r="1.500" fill="#fff"/>'


ART = f"""{shaded("berg", "M-10 214 L50 130 L96 158 L150 104 L214 190 L262 160 L330 206 L460 190 V270 H-10Z", "#ffffff", "#dcebf0", "#b9d3dc", line("M56 160 l20 30 M150 134 l24 36", 3, "#c4dbe3"))}<path d="M-10 236 C100 222 300 262 460 292 V340 H-10Z" fill="#f2f9fb"/><path d="M-10 258 C100 246 300 284 460 308 V340 H-10Z" fill="#d3e6ec"/>
{at(94, 238, 0, at(-14, 0, 0, '<path d="M-10 0 C-10 -8 8 -10 22 -4 C26 0 22 4 16 4 H-10Z" fill="#c97f6a"/>') + '<path d="M2 2 C2 -6 20 -8 34 -2 C38 2 34 6 28 6 H2Z" fill="#e8a08a"/>' + shaded("b1", "M-24 -8 C-36 -50 -30 -110 -6 -124 C22 -128 40 -90 38 -44 C38 -18 26 2 8 4 C-6 4 -20 2 -24 -8Z", *INKS, '<path d="M14 -130 C2 -100 0 -40 2 10 H50 V-130Z" fill="#f7f4ee"/>') + shaded("fl1", tube((-8, -92, 9), (-26, -64, 8), (-36, -34, 4)), *INKS) + at(4, -132, 0, head("a"), .92))}
{at(258, 240, 11, '<path d="M-116 4 C-130 -8 -142 -8 -150 0 C-144 4 -146 10 -138 12 C-130 14 -120 12 -114 10Z" fill="#c97f6a"/><path d="M-112 -6 C-126 -20 -140 -20 -148 -12 C-142 -8 -144 -2 -136 0 C-128 2 -118 2 -110 0Z" fill="#e8a08a"/>' + shaded("f2", tube((40, -24, 10), (24, -66, 9), (-4, -88, 4)), *far(INKS)) + shaded("b2", "M-116 0 C-110 -34 -50 -56 16 -54 C60 -52 92 -36 96 -10 C96 10 60 22 0 22 C-50 24 -108 20 -116 0Z", *INKS, '<path d="M-120 4 C-60 -14 30 -20 100 -18 V40 H-120Z" fill="#f7f4ee"/>') + shaded("f1", tube((44, -18, 11), (8, -14, 10), (-34, 4, 4)), *INKS) + at(104, -34, -8, head("c"), 1.05))}
<g fill="#ffffff"><circle cx="128" cy="236" r="6"/><circle cx="112" cy="222" r="4"/><circle cx="382" cy="292" r="7"/><circle cx="398" cy="280" r="5"/><circle cx="412" cy="292" r="4"/></g>{line("M60 268 C100 264 140 266 170 272 M40 282 C90 278 130 280 160 286", 3, "#b9d3dc")}"""
save(__file__, ART)
