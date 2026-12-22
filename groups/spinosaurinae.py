"""Spinosaurus swimming: tall sail, paddle tail, crocodile snout, short legs."""
from _card import STONE, STONE_FAR, save, shaded
from _theropod import arm, at, body, eye, leg, line, teeth

BODY = [(24, 196, 3), (70, 186, 8), (126, 178, 15), (180, 178, 25), (232, 182, 29), (278, 176, 23), (308, 160, 15), (326, 146, 13)]
SAIL = "M136 172 C146 128 172 74 214 54 C250 46 284 84 292 160 L240 190Z"
FIN = "M16 196 C20 164 44 148 70 150 C100 152 126 158 146 166 L146 192 C120 206 96 226 70 226 C42 226 22 216 16 196Z"
spines = "".join(line(f"M{150 + i * 14} 176 Q{158 + i * 13} 120 {172 + i * 12} {40 + abs(i - 3.5) * 5}", 3, "#776c57") for i in range(10))
rays = "".join(line(f"M{34 + i * 14} {192 - i * 1.6} L{24 + i * 14} 140 M{34 + i * 14} {192 - i * 1.6} L{24 + i * 14} 236", 2.4, "#776c57") for i in range(9))
HEAD = "M-12 -12 C2 -24 20 -23 34 -16 C54 -9 74 -7 88 -8 C100 -10 108 -4 107 4 C106 10 98 11 92 7 C74 8 50 11 22 16 C-2 20 -16 8 -12 -12Z"
JAW = "M2 14 C26 16 60 11 90 9 C102 10 104 15 96 18 C72 21 40 26 10 27Z"

ART = f"""<path d="M0 34 Q28 24 56 34 T112 34 T168 34 T224 34 T280 34 T336 34 T392 34 T448 34 V333 H0Z" fill="#dedad2"/>
<path d="M0 34 Q28 24 56 34 T112 34 T168 34 T224 34 T280 34 T336 34 T392 34 T448 34" fill="none" stroke="#f9f8f5" stroke-width="5"/>
<g fill="none" stroke="#f9f8f5" stroke-width="3" stroke-linecap="round"><circle cx="418" cy="96" r="6"/><circle cx="428" cy="76" r="4"/><circle cx="412" cy="70" r="3"/><path d="M40 286 q14 -9 28 0 t28 0 M300 296 q14 -9 28 0 t28 0"/></g>
{leg("far", (196, 194), (206, 222), (166, 238), (142, 258), 15, far=True, rot=50, s=.95)}
{arm("arm2", (278, 188), (296, 214), (324, 216), 9, reach=10, nail=12, far=True)}
{shaded("sail", SAIL, "#b7ad97", "#8c826c", "#665d4b", spines)}
{shaded("fin", FIN, "#b7ad97", "#8c826c", "#665d4b", rays)}
{body("body", BODY)}
{leg("near", (176, 190), (184, 226), (142, 230), (112, 246), 18, rot=40, s=1)}
{at(326, 140, 6, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + teeth(92, 6, 36, 13, 12, 6) + shaded("head", HEAD, *STONE) + '<path d="M28 -18 C32 -28 42 -28 48 -12Z" fill="#776c57"/>' + line("M100 8 C94 6 90 6 84 7 C64 9 44 11 28 14") + eye(20, -9) + '<ellipse cx="62" cy="-4" rx="3" ry="1.600" fill="#2f2a1e"/>', 1)}
{arm("arm", (266, 192), (272, 222), (300, 234), 11, reach=11, nail=16)}"""
save(__file__, ART)
