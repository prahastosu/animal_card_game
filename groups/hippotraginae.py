"""Gemsbok on a dune crest: rapier horns, black and white face mask, dark leg bands."""
from _mammal import *

HIDE = fur("#b9a48e")
WHITE = "#faf4ea"
INKY = "#2b2422"
HORNS = ("#6b625c", "#3f3835", "#262120")
BODY = [(98, 156, 32), (140, 148, 43), (196, 150, 45), (250, 144, 42)]
NECK = [(238, 144, 36), (280, 108, 25), (304, 80, 19)]
leg_ = lambda n, j, w, t: hoof(n, j, w, t, f'<path d="M0 246 H448 V333 H0Z" fill="{WHITE}"/><path d="M0 230 H448 V247 H0Z" fill="{INKY}"/>')
ART = f"""<circle cx="80" cy="70" r="28" fill="#f6cf6a"/><path d="M0 262 C80 230 160 240 230 262 C310 286 380 250 448 236 V333 H0Z" fill="#ecc98a"/>
{shaded("dune", "M-10 306 C90 282 180 290 260 288 C340 286 400 300 460 312 V350 H-10Z", "#f0cf92", "#dba75e", "#b98544")}
<g transform="translate(62 80) scale(.73)">{tailed("tail", [(72, 142, 6), (52, 164, 5), (46, 190, 4)], HIDE)}<path d="M42 180 C28 206 30 236 40 256 C54 236 58 206 50 180Z" fill="{INKY}"/>
{leg_("hf", [(126, 170), (148, 214), (132, 250), (138, 285)], 20, far(HIDE))}{leg_("af", [(252, 166), (274, 214), (270, 250), (274, 285)], 17, far(HIDE))}
{trunk("body", BODY, HIDE, WHITE, stripe(BODY, -.55, 10, INKY), low=1.05)}{shaded("neck", tube(*NECK), *HIDE, stripe(NECK, -.9, 6, INKY))}
{leg_("h", [(108, 166), (134, 218), (112, 254), (118, 288)], 34, HIDE)}{leg_("a", [(236, 162), (250, 218), (244, 254), (246, 288)], 26, HIDE)}
{at(318, 66, 18, curved("h2", [(2, -20, 5.500), (-18, -66, 4.500), (-44, -116, 1.500)], far(HORNS), "#8a807a") + shaded("head", "M-28 -10 C-24 -30 0 -30 16 -20 C34 -12 56 -4 66 4 C72 14 60 21 48 20 C30 24 8 24 -10 20 C-28 16 -34 2 -28 -10Z", *fur(WHITE, .5, .16), f'<path d="M-34 -34 H2 C-4 -16 -10 0 -16 26 H-40Z" fill="{HIDE[1]}"/><path d="M4 -26 L18 -20 C16 -4 10 8 0 24 L-10 22 C0 8 4 -8 4 -26Z M26 -16 C36 -10 48 -4 54 0 C50 10 42 16 32 14 C32 4 30 -6 26 -16Z" fill="{INKY}"/>') + ear("e", -20, -12, -54, 7, 24, HIDE, WHITE, .5) + curved("h1", [(-6, -20, 6.500), (-30, -66, 5), (-60, -114, 1.500)], HORNS, "#8a807a") + look(12, -9, 4.800, "#4a2c18", INKY) + nose(64, 6, 4.600, "#1b1615") + line("M58 15 C50 17 44 16 38 13", 2, "#8a8078"), 1.02)}</g>"""
save(__file__, ART)
