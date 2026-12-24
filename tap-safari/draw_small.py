"""A third set of animals drawn for the game, mostly small ones: birds, owls, snakes, lizards, furry animals, monkeys and beetles, one tool per body type."""
from draw_more import *  # noqa: F403 -- first, it puts the card tools on the path
from draw_more import BLACK, CAT, INK, WHITE, antler, bars_, bear, cat, dog, freckles, hoofed, legs_dotted, twist, wolf_patches  # noqa: F401
from _bug import legs as bug_legs
from _bug import oval, shine
from _feather import bill, folded, shank
from _reptile import crest, dots, forked, limb, rings, stripe
from _theropod import feathers

D = lambda d, c: f'<path d="{d}" fill="{c}"/>'  # noqa: E731
E = lambda x, y, rx, ry, c, r=0: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" transform="rotate({r} {x} {y})"/>'  # noqa: E731
STANDING = [(118, 214, 12), (156, 196, 34), (206, 180, 48), (252, 158, 42), (276, 128, 30)]


def bird(back, belly, head=None, beak=(INK, 26, 14, 0), legs=("#5a4a40", 46), tail=(74, 16), wing=None, tips=None, neck=0, hood="", marks="", crest_="", over="", eye="#2a1810", big=1.0, tail_c=None, bar="", low=.8, behind=""):
    """A bird standing sideways. beak = colour, length, depth, hook; legs = colour, length (0: it swims); neck = how far a long neck reaches up.
    `hood` colours parts of the head and `crest_` stands behind it, both around its middle (0, 0); `bar` marks the wing, `marks` the body."""
    skin, long = fur(back) if isinstance(back, str) else back, legs[1]
    points = STANDING[:3] + ([(248, 170, 38), (276, 150, 20), (284, 146 - neck * .5, 12), (294, 140 - neck, 11)] if neck else STANDING[3:])
    x, y, r = (300, 132 - neck, .72 * big) if neck else (292, 100, big)
    tone, wing_, quill = fur(head) if isinstance(head, str) else head or skin, wing or skin, tail_c or tips or far(skin)
    wing_, quill = (fur(c) if isinstance(c, str) else c for c in (wing_, quill))
    up = 222 + long
    return (behind + feathers(128, 210, 160, 186, 5, tail[0], tail[1], quill[1:]) + (shank("lf", (212, 218), (222, up - long * .5), (232, up - 2), 15, far(skin), legs[0], 1.2) if long else "")
            + shaded("body", tube(*points), *skin, (D(f"M96 226 C150 {250 - 46 * low:.0f} 210 {232 - 46 * low:.0f} 262 {188 - 40 * low:.0f} C276 {170 - 40 * low:.0f} 290 160 330 130 V270 H96Z", belly) if belly else "") + marks)
            + (shank("l", (190, 222), (200, up - long * .5), (194, up), 18, skin, legs[0], 1.2) if long else "")
            + folded("w", 246, 178, -8, 136, 62, wing_, fur(tips) if isinstance(tips, str) else tips, 5, 1, bar)
            + at(x, y, 4, crest_ + bill("b", 24, 3, 4, beak[1] + 10 * (beak[1] < 50), beak[2] * 1.2, fur(beak[0]), beak[3]) + shaded("head", "M-34 6 C-36 -24 -12 -36 10 -32 C30 -28 38 -8 32 8 C22 28 -26 32 -34 6Z", *tone, hood) + look(12, -8, 5.8, eye, "#8a8078" if int(tone[1][1:3], 16) < 72 else INK) + over, r))


def owl(coat, face, belly, iris="#f0b52a", marks="", tufts=False, legs_="#d9b98a", ring=None):
    """An owl looking straight at you."""
    side = lambda k: at(224 + k * 62, 150, 0, D("M-14 -34 C24 -20 34 60 4 116 C-14 90 -22 20 -14 -34Z", far(coat)[1]), k, 1)  # noqa: E731
    eye_ = lambda k: E(224 + k * 27, 106, 31, 32, face) + E(224 + k * 25, 106, 17, 17, ring or iris) + E(224 + k * 25, 106, 14.500, 14.500, iris) + E(224 + k * 24, 106, 8, 8, INK) + E(221 + k * 24, 102, 2.500, 2.500, "#ffffff")  # noqa: E731
    return (D("M196 268 L186 312 L224 300 L262 312 L252 268Z", far(coat)[2])
            + shaded("body", "M224 48 C160 48 150 96 152 150 C154 230 180 282 224 282 C268 282 294 230 296 150 C298 96 288 48 224 48Z", *coat, E(224, 214, 48, 74, belly) + marks)
            + side(-1) + side(1) + ("".join(D(f"M{224 + k * 58} 84 L{224 + k * 56} 32 L{224 + k * 18} 64Z", coat[1]) for k in (-1, 1)) if tufts else "")
            + eye_(-1) + eye_(1) + D("M214 114 C218 108 230 108 234 114 L224 136Z", "#4a4038") + "".join(E(224 + k * 22 + j * 9, 286, 6, 9, legs_) for k in (-1, 1) for j in (-1, 0, 1)))


SNAKE = [(14, 250, 2.5), (56, 270, 8), (104, 258, 13), (146, 232, 16), (190, 230, 17), (232, 250, 17), (276, 260, 16), (316, 240, 14), (344, 212, 13)]


def snake(skin, belly=None, marks="", head=None, face="", iris="#d9a03a", s=1.0):
    """A snake sliding along; `marks` lie on the body, `face` around the middle of the head."""
    return (shaded("body", tube(*SNAKE), *skin, (stripe(SNAKE, -.85, 9, belly) if belly else "") + marks)
            + at(352, 204, -16, forked(50, 5, -4, "#d23c3c") + shaded("head", "M-16 -10 C-6 -24 28 -20 46 -9 C56 -2 58 6 52 12 C36 19 8 20 -14 14Z", *(head or skin), face) + line("M53 9 C38 10 24 10 10 11", 2, INK) + look(26, -5, 5.4, iris, INK), 1.12 * s))


LIZARD = [(16, 270, 2.5), (72, 262, 8), (128, 246, 14), (184, 226, 25), (244, 216, 27), (292, 200, 17)]


def lizard(skin, belly, marks="", head=None, face="", spikes="", legs_=None, iris="#e0a030", nail=INK, fat=1.0, over=""):
    body, leg_ = [(x, y, r * fat) for x, y, r in LIZARD], legs_ or skin
    return (limb("hf", [(188, 232), (214, 254), (202, 284)], 17, far(leg_), 4, 10, nail=nail) + limb("af", [(268, 216), (296, 240), (292, 278)], 15, far(leg_), 4, 10, nail=nail) + spikes
            + trunk("body", body, skin, belly, marks) + limb("h", [(170, 236), (150, 262), (160, 292)], 21, leg_, 4, 10, nail=nail) + limb("a", [(248, 222), (240, 256), (258, 290)], 18, leg_, 4, 10, nail=nail)
            + at(314, 186, 4, over + shaded("head", "M-32 2 C-30 -24 4 -30 26 -20 C46 -12 62 0 60 10 C56 20 30 24 4 24 C-18 24 -32 18 -32 2Z", *(head or skin), face) + line("M58 12 C42 14 26 14 10 12", 2.2, INK) + look(20, -8, 6, iris, INK)))


def beast(coat, belly, tail=((84, 222, 9), (52, 226, 7), (24, 214, 4)), ears=(13, 15, .1), snout=0, slim=1.0, marks="", tail_marks="", face="", over="", legs_=None, inner="#d9a592", tall=0, eye="#24170f", nose_="#3a2a24", s=1.0, back="", tail_c=None):
    """A small furry animal on short legs: ground squirrel, marten, mongoose, wombat... slim < 1 is a thin body, `tall` gives longer legs, `snout` a longer nose."""
    body = [(98, 226 - tall, 22 * slim), (140, 212 - tall, 40 * slim), (204, 206 - tall, 43 * slim), (262, 202 - tall, 37 * slim), (296, 184 - tall, 27 * slim)]
    low, leg_ = 26 * (1 - slim), legs_ or coat
    return at(0, low, 0, (tailed("tail", [(x, y - tall, r) for x, y, r in tail], tail_c or coat, tail_marks) if tail else "")
              + paw("hf", [(134, 222 - tall), (152, 256 - tall * .4), (146, 290 - low)], 22, far(leg_)) + paw("af", [(280, 212 - tall), (296, 254 - tall * .4), (296, 290 - low)], 20, far(leg_)) + back
              + trunk("body", body, coat, belly, marks) + paw("h", [(118, 220 - tall), (134, 256 - tall * .4), (118, 292 - low)], 30, leg_) + paw("a", [(258, 212 - tall), (262, 254 - tall * .4), (262, 292 - low)], 26, leg_)
              + at(322, 164 - tall, 6, ear("e2", 6, -26, 14, ears[0] * .9, ears[1], far(coat), inner, ears[2])
                   + shaded("head", f"M-36 0 C-38 -26 -12 -36 10 -30 C28 -24 {38 + snout * .4} -14 {50 + snout} 0 C{58 + snout} 8 {52 + snout} 18 {42 + snout} 19 C24 26 -4 30 -20 24 C-32 18 -36 10 -36 0Z", *coat, face)
                   + ear("e", -14, -26, -14, *ears[:2], coat, inner, ears[2]) + look(20, -8, 5.8, eye, INK) + nose(51 + snout, 4, 6, nose_) + line(f"M{48 + snout} 14 Q{38 + snout} 20 26 17", 2, INK) + over, s))


def monkey(coat, face, tail="long", hands=None, mane_="", hood="", muzzle=None, over="", belly=None, eye="#6a3c1c", tail_marks="", ears=True, legs_=None):
    """A monkey sitting, its face turned to you. tail: long, curl or none."""
    path = {"long": [(150, 262, 11), (104, 276, 10), (62, 252, 9), (52, 200, 8), (66, 150, 7)], "curl": [(150, 262, 13), (98, 280, 12), (52, 258, 11), (42, 210, 10), (72, 182, 8), (96, 204, 6), (82, 222, 4)], "none": []}[tail]
    h, leg_ = hands or far(coat), legs_ or coat
    return ((tailed("tail", path, coat, tail_marks) if path else "") + shaded("af", tube((234, 176, 17), (274, 216, 13), (282, 268, 9)), *far(coat)) + hand(284, 274, 14, .8, far(h))
            + shaded("body", tube((168, 256, 40), (188, 212, 44), (212, 168, 38), (222, 138, 27)), *coat, E(228, 214, 26, 50, belly, 20) if belly else "")
            + shaded("h", tube((168, 262, 36), (218, 236, 27), (232, 272, 13)), *leg_) + hand(238, 284, 6, .9, h) + shaded("a", tube((206, 170, 21), (226, 222, 15), (262, 256, 9)), *coat) + hand(266, 260, 34, .8, h)
            + at(240, 104, 0, mane_ + ("".join(E(k * 40 + 4, 0, 13, 16, coat[2]) + E(k * 41 + 4, 1, 8, 11, face) for k in (-1, 1)) if ears else "") + shaded("head", "M-36 0 C-38 -30 -16 -42 6 -42 C30 -42 48 -28 46 0 C44 26 26 40 6 40 C-16 40 -34 26 -36 0Z", *coat, E(6, 8, 30, 30, face) + hood)
                 + E(6, 20, 19, 15, muzzle or mix(face, "#1e120c", .12)) + "".join(E(6 + k * 13, -4, 7.500, 8, eye) + E(7 + k * 13, -4, 4.500, 5, INK) + E(5 + k * 13, -7, 1.800, 1.800, "#ffffff") for k in (-1, 1))
                 + "".join(E(6 + k * 5, 13, 2.500, 2, INK) for k in (-1, 1)) + line("M-4 24 Q6 31 17 24", 2.4, INK) + over))


def beetle(shell, collar=None, marks="", horns="", legs_=INK, head=None, w=62):
    """A beetle from above, walking right."""
    dark = fur(legs_)
    feet = lambda k: [[(196, 166 + k * 40), (164, 166 + k * 78), (132, 166 + k * 96)], [(236, 166 + k * 44), (238, 166 + k * 88), (222, 166 + k * 112)], [(274, 166 + k * 38), (306, 166 + k * 72), (322, 166 + k * 100)]]  # noqa: E731
    return (bug_legs(feet(-1) + feet(1), 9, dark) + horns + oval("head", 334, 166, 26, 26, head or collar or shell) + oval("collar", 304, 166, 27, w * .78, collar or shell)
            + oval("case", 204, 166, 96, w, shell, marks + line("M-96 0 H92", 3, mix(shell[2], "#000000", .3)) + shine(f"M-50 {-w * .62:.0f} Q0 {-w * .84:.0f} 50 {-w * .6:.0f}", 8, .35)) + "".join(E(350, 166 + k * 13, 4.500, 5.500, INK) for k in (-1, 1)))


CAP = "M-40 -40 H44 V-14 C24 -22 0 -20 -14 -4 L-40 6Z"  # crown of a bird's head, down to the eye
BIB = "M-44 6 C-10 10 14 4 44 0 V40 H-44Z"
MASK = "M44 -16 L4 -18 L-34 -8 L-30 4 L4 2 L44 4Z"
blot = lambda points, step, r, c, core=None, off=.1, start=8, k=1.5: dots(points, step, r, c, off, start, None, k) + (dots(points, step, r * .55, core, off, start, None, k) if core else "")  # noqa: E731
STRIPE3 = [(98, 226, 22), (140, 212, 40), (204, 206, 43), (262, 202, 37), (296, 184, 27)]
BUSHY = ((88, 218, 12), (60, 196, 20), (40, 156, 24), (34, 116, 15))
THICK = ((86, 226, 12), (50, 236, 15), (14, 244, 13), (-14, 246, 5))
STUB = ((86, 214, 10), (72, 208, 7))
RAT = ((84, 230, 6), (44, 246, 5), (0, 238, 3.5), (-28, 222, 2))
antenna = line("M350 158 C376 140 392 120 396 98 M350 174 C376 192 392 212 396 234", 4, INK)

SMALL = {
    # ---- Antarctica and the Arctic
    "sheathbill": bird(WHITE, None, beak=("#d9b8a0", 20, 17, 0), legs=("#8a94a0", 34), hood=E(26, 2, 12, 12, "#f0c8bc")),
    "skua": bird("#6b5442", "#8f7660", beak=(INK, 28, 15, .3), legs=("#3a3438", 34), bar=E(-92, 14, 16, 8, "#f3ece0"), low=.7),
    "snow-petrel": bird(WHITE, None, beak=(INK, 18, 12, .3), legs=("#6a7480", 22), tail=(58, 16)),
    "shag": bird("#26343f", "#ffffff", beak=("#c98a4a", 34, 9, .3), legs=("#e39a90", 26), tail=(80, 12), neck=46, hood=D(BIB, "#ffffff") + E(28, -14, 9, 8, "#f0a428"), eye="#2f7fd0", low=1.15),
    "antarctic-tern": bird("#aab6c0", "#c6cfd6", "#e9eef0", beak=("#d8372c", 34, 9, 0), legs=("#d8372c", 18), tail=(116, 9), tips="#dfe5e8", hood=D(CAP, "#24262c"), big=.86),
    "arctic-tern": bird("#b4bfc8", "#eef1f2", "#ffffff", beak=("#c8202c", 32, 9, 0), legs=("#c8202c", 14), tail=(128, 8), tips="#f4f6f7", hood=D(CAP, "#1c1e24"), big=.82),
    "giant-petrel": bird("#7d6f62", "#a39686", "#cfc6b8", beak=("#e0c98a", 40, 20, .4), legs=("#5a5450", 28), hood=E(30, -10, 14, 8, "#e0c98a")),
    "snowy-owl": owl(WHITE, "#ffffff", "#ffffff", "#f7c52a", "".join(E(x, y, 6, 2.500, "#6a6460") for x, y in [(190, 160), (212, 172), (236, 160), (258, 172), (196, 196), (222, 204), (250, 198), (206, 230), (238, 232), (222, 254), (180, 128), (268, 130), (206, 62), (242, 62)]), legs_="#f3f0ea"),
    "ptarmigan": bird(WHITE, None, beak=(INK, 14, 11, .2), legs=("#f0ede6", 28), tail=(44, 18), tail_c="#2a2628", hood=D("M44 -10 H18 V-4 H44Z", INK) + E(10, -22, 9, 4, "#d8372c"), low=0),
    "snow-bunting": bird("#ffffff", None, beak=("#e8a33a", 16, 13, 0), wing="#2f2c30", tips="#1c1a1e", legs=("#3a3438", 30), bar=E(-34, 0, 26, 24, "#ffffff")),
    "snow-goose": bird(WHITE, None, beak=("#e58a86", 32, 20, 0), legs=("#e0707a", 40), neck=62, tips="#26262c", big=1.15, tail_c="#ffffff", tail=(40, 14)),
    "eider": bird("#fbfaf6", None, beak=("#8f9a78", 34, 18, 0), legs=("#8f9a78", 0), wing="#f3f0e8", tips="#1f1d22", marks=D("M90 210 C140 196 230 214 330 190 V280 H90Z", "#1f1d22"), hood=D("M-40 -44 H44 V-12 C20 -14 0 -16 -18 -2 H-40Z", "#1f1d22") + E(-22, 10, 14, 10, "#9ccf9a")),
    "lemming": beast(fur("#b5793c"), "#ecd9b4", STUB, (9, 9, 0), -8, .98, D("M90 150 H300 V186 C240 176 160 178 96 196Z", "#3f2c1e"), face=D("M-40 -40 H20 C0 -22 -12 -8 -14 10 H-40Z", "#3f2c1e"), tall=-34, s=1.4),
    "ground-squirrel": beast(fur("#a98a62"), "#dba666", ((86, 222, 10), (54, 220, 11), (22, 210, 8)), (8, 9, 0), 0, .86, freckles(STRIPE3, 6, (.7, .3, -.1), 2.6, "#f3ead8"), D("M0 180 H34 V250 H0Z", "#3a2c22"), tall=-14, s=1.15),
    "wolverine": beast(fur("#4a3428"), None, THICK, (12, 13, .1), 4, 1.02, D("M80 214 C140 176 230 180 306 196 L300 214 C230 204 150 204 92 236Z", "#c9a066"), face=D("M-40 -34 H18 V-20 C0 -20 -12 -12 -20 0 H-40Z", "#a88a66"), tall=16),
    # ---- Australian bush
    "wombat": beast(fur("#8a6f58"), None, STUB, (13, 16, .3), 0, 1.12, legs_=fur("#7a604c"), tall=-22, s=1.2),
    "quokka": beast(fur("#a07850"), "#d9bd94", RAT, (13, 14, .1), -6, 1.0, over=line("M44 13 Q32 24 18 17", 2.6, INK), tall=-18, s=1.25),
    "numbat": beast(fur("#b8683a"), "#f3dfc4", ((86, 222, 10), (50, 220, 16), (14, 206, 17), (-10, 190, 6)), (9, 20, .6), 22, .82, bars_(range(116, 220, 17), 160, 224, "#fbf3e4", 6) + D("M90 160 H214 V236 H90Z", "#4a2c2033"), face=line("M-30 4 L64 2", 7, "#2f1e18")),
    "quoll": beast(fur("#8a6242"), "#f0e0c8", ((86, 224, 9), (48, 226, 10), (8, 218, 9), (-16, 212, 4)), (12, 18, .4), 12, .84, spots([(120, 196, 7), (146, 180, 6), (152, 210, 7), (180, 190, 8), (208, 176, 6), (212, 206, 7), (238, 190, 7), (264, 178, 6), (268, 206, 6), (128, 222, 5)], "#fbf6ea")),
    "echidna": beast(fur("#5a4234"), None, None, (4, 4, 0), 52, 1.0, back="".join(at(112 + i * 13, 188 - 26 * sin(i / 14 * pi), -68 + i * 5.4, D("M-5 8 L0 -46 L5 8Z", "#e9d8ac" if i % 2 else "#4a362a")) for i in range(15)), marks="".join(at(118 + i * 15 + j * 7, 176 + j * 18, -50 + i * 4, D("M-4 6 L0 -24 L4 6Z", "#e9d8ac" if (i + j) % 2 else "#33241c")) for j in range(3) for i in range(11)), tall=-26, s=0.85),
    "kookaburra": bird("#7a5a42", "#f6efe0", "#f6efe0", beak=("#4a4038", 50, 25, .1), legs=("#8a7a6a", 26), tail=(78, 16), tail_c="#a8683a", hood=D("M-40 -10 L10 -12 L10 0 L-40 12Z", "#5a4030") + D("M-30 -40 H20 V-26 C0 -30 -16 -24 -26 -14Z", "#7a5a42"), bar=E(-26, -8, 16, 9, "#6fb4dc"), big=1.16, low=1.1),
    "galah": bird("#e8788c", None, beak=("#e6dcc8", 18, 28, .6), legs=("#8a8078", 24), wing="#a9b0b8", tips="#7c848e", tail_c="#8f98a2", hood=D("M-44 -44 H44 V-20 C20 -24 -10 -18 -44 -6Z", "#f7ccd2"), crest_=D("M-28 -18 C-34 -44 -10 -48 14 -30Z", "#f7ccd2")),
    "lorikeet": bird("#3f9a48", "#e8542c", "#3b5fc4", beak=("#e8542c", 18, 26, .6), legs=("#6a6460", 24), tail=(96, 12), hood=D("M-44 8 L-20 -4 L-10 40 H-44Z", "#b8d44a"), marks=D("M190 226 C220 216 240 200 250 190 L270 250 H190Z", "#3b5fc4"), eye="#d8372c", low=1.0),
    "budgerigar": bird("#7cc83c", None, "#f7e04a", beak=("#d9b46a", 12, 20, .6), legs=("#8f9aa8", 22), tail=(110, 9), tail_c="#2f5f9a", wing="#c9d84a", tips="#4a5a30", hood=line("M-34 -20 q12 6 8 22 M-22 -26 q12 8 8 26", 3, INK) + E(8, 18, 6, 5, "#5a4ac0"), bar=bars_(range(-88, -6, 13), -18, 20, "#2f2c22", 4)),
    "fairywren": bird("#26304a", "#e9edf2", "#2f86e0", beak=(INK, 16, 9, 0), legs=("#5a4a44", 38), tail=(0, 1), wing="#7a5c46", hood=D(MASK, INK) + D("M-44 6 C-16 14 14 14 34 8 V40 H-44Z", "#1c2440"), behind=at(136, 200, -20, "".join(at(0, 0, -76 + k * 5, D("M0 -6 L104 -7 V7 L0 6Z", "#2c5ca8" if k % 2 else "#3f78cc")) for k in range(4)))),
    "magpie-au": bird("#26262c", None, beak=("#c3ccd6", 30, 15, .1), legs=(INK, 34), hood=D("M-44 -10 L-14 -20 L-10 40 H-44Z", "#ffffff"), bar=E(-34, -8, 34, 12, "#ffffff"), eye="#c8702c", tail_c="#f4f4f2"),
    "black-swan": bird("#2f2c32", None, beak=("#d8302c", 32, 22, 0), legs=(INK, 0), neck=104, wing="#3c3840", big=1.1, tail=(36, 14), hood="", over=E(45, 6, 3, 5, "#ffffff")),
    "thorny-devil": lizard(fur("#d9953c"), "#f0d9a4", dots(LIZARD, 9, 14, "#8a4a24", .3, 6, None, 1.1), spikes=crest([(x, y, r * 1.1) for x, y, r in LIZARD], 20, 9, "#b87030", 4, None, 4), face=E(-6, -16, 14, 10, "#8a4a24"), over=D("M-12 -16 L-8 -46 L6 -20Z M8 -18 L18 -38 L24 -16Z", "#b87030"), fat=1.12),
    "perentie": lizard(fur("#8a6a48"), "#f3e6c8", dots(LIZARD, 5, 6, "#f0dc9c", .55, 4) + dots(LIZARD, 5, 6, "#f0dc9c", .05, 6) + dots(LIZARD, 5, 5, "#5a4030", .3, 5), face=dots([(-30, 0, 16), (20, 2, 16), (50, 6, 8)], 4, 3, "#f0dc9c", .2)),
    "carpet-python": snake(fur("#6a5638"), "#efe0b4", blot(SNAKE, 5, 9, "#241c14", "#e6d29a", .15)),
    "taipan": snake(fur("#a88448"), "#f3e2b0", dots(SNAKE, 4, 2.4, "#5a4020", .3, 6), fur("#3a2c22")),
    # ---- mountains
    "marmot": beast(fur("#a07c54"), "#d9b482", ((86, 222, 11), (54, 226, 12), (24, 218, 9)), (10, 11, 0), 0, 1.06, D("M96 150 H300 V190 C240 176 160 178 96 200Z", "#7a5a3e"), D("M0 180 H36 V250 H0Z", "#33241c"), D("M-40 -40 H30 V-18 C6 -22 -20 -16 -40 -4Z", "#4a382c"), tall=-20, s=1.12),
    "pika": beast(fur("#a88a64"), "#e9dcc0", None, (17, 17, 0), -10, 1.0, tall=-34, s=1.4),
    "monal": bird("#2f3f9a", None, "#1f9a6a", beak=("#8a7a68", 24, 14, .4), legs=("#8a7a5a", 34), tail=(76, 20), tail_c="#c9742c", wing="#5a4ab0", tips="#2a2c6a", hood=E(16, -6, 16, 12, "#4aa8e8"), marks=D("M236 210 C240 170 256 130 266 100 L330 90 V200Z", "#c96a2c") + D("M130 200 L176 160 L196 170 L150 226Z", "#f3efe6"), crest_=line("M-10 -26 C-14 -50 -26 -60 -34 -62 M-4 -28 C-4 -54 -12 -68 -18 -72 M4 -28 C8 -52 4 -66 0 -72", 3, "#1f8a62") + spots([(-34, -62, 6), (-18, -73, 6), (0, -73, 6)], "#2fb07c")),
    "golden-pheasant": bird("#d8342c", None, "#f5b52a", beak=("#e6c86a", 16, 12, .3), legs=("#c9a04a", 38), tail=(190, 14), tail_c="#a8743c", wing="#2f5a9a", tips="#7a3a24", marks=D("M112 220 C120 180 160 150 190 140 V190 L140 230Z", "#f5b52a"), hood=D("M-44 -6 C-24 2 -16 16 -16 40 H-44Z", "#e8822c"), crest_=D("M12 -30 C-10 -44 -44 -28 -58 6 C-34 0 -12 -8 6 -18Z", "#f7c43a") + D("M-20 6 C-40 14 -48 36 -40 60 C-12 60 14 42 20 26Z", "#e8822c") + bars_((-34, -20, -6), 14, 52, INK, 3)),
    "chough": bird("#26262c", None, beak=("#f2c230", 28, 10, .4), legs=("#e0452c", 34), wing="#33333c"),
    "wallcreeper": bird("#9aa3ac", "#4a4c54", beak=(INK, 44, 7, .6), legs=("#3a3438", 28), wing="#3a3a42", tips="#24242a", bar=E(-46, 0, 34, 18, "#d8304a") + spots([(-96, 4, 5), (-84, 16, 5)], "#ffffff"), tail=(46, 14)),
    "spectacled-bear": bear(fur("#33292a"), "#e6cf9c", face=line("M4 -26 C22 -36 40 -22 38 -4 C34 10 14 10 6 0", 7, "#e9d3a0"), s=.95),
    "snow-monkey": monkey(fur("#a8977e"), "#e07a68", "none", far(fur("#8a7a66")), "".join(at(6, 0, a, D("M-16 -34 L0 -62 L16 -34Z", "#b8a88e")) for a in range(-130, 131, 26))),
    "golden-monkey": monkey(fur("#e08a34"), "#8fbfe0", "long", far(fur("#5a4030")), "".join(at(6, 0, a, D("M-16 -34 L0 -60 L16 -34Z", "#e89a3c")) for a in range(-130, 131, 26)), belly="#f3cf8a", muzzle="#e9d8c8", ears=False),
    "gelada": monkey(fur("#7a5a40"), "#5a4438", "long", far(fur("#3a2c24")), "".join(at(6, 0, a, D("M-20 -30 L0 -84 L20 -30Z", "#8f6c4c" if a % 40 else "#a07c58")) for a in range(-150, 151, 20)), ears=False, belly="#7a5a40") + D("M214 178 C224 168 236 170 242 182 L228 212Z", "#d8485a"),
    "markhor": hoofed(fur("#b08a64"), "#e9d9c0", twist("i1", [(-6, -24, 9), (-34, -48, 9), (-14, -78, 8), (-48, -104, 6), (-34, -140, 1.5)]), twist("i2", [(6, -24, 8), (26, -48, 8), (8, -78, 7), (34, -106, 5), (22, -138, 1.5)]), over=D("M-24 22 L-22 72 L-10 44 L-2 78 L6 42 L16 60 L18 24Z", "#4a382c")),
    "chamois": hoofed(fur("#9a6a42"), "#cda67a", curved("i1", [(-2, -24, 5), (-2, -58, 4), (-14, -74, 3), (-24, -62, 1.5)], ("#5a4c40", "#33291f", "#1e1712")), face=D("M-40 -40 H80 V40 H-40Z", "#f3e4c8") + line("M-24 -2 L52 8", 8, "#33241c"), legs_=fur("#5a4030")),
    # ---- desert
    "sand-cat": cat(fur("#dcb882"), "#f9eedb", rings([(74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6)], 7, 3, "#5a4030", 14), leg_marks=("", "", bars_((100, 118), 200, 226, "#7a5a3c", 5), bars_((270, 284), 200, 226, "#7a5a3c", 5)), over=ear("e3", -34, -26, -34, 19, 34, fur("#dcb882"), "#f3d9c0", .4), face=line("M14 -4 L-20 10", 5, "#b0703c")),
    "horned-lizard": lizard(fur("#c49a68"), "#f0e2c4", dots(LIZARD, 8, 9, "#6a4830", .4, 7), spikes=crest(LIZARD, 11, 6, "#9a7048", 6, None, 3), over="".join(at(-24, -8, a, D("M-7 0 L0 -34 L7 0Z", "#9a6a44")) for a in (-80, -50, -20)), fat=1.3),
    "collared-lizard": lizard(fur("#2f9ab0"), "#e9e6c0", dots(LIZARD, 4, 3, "#e9f2c8", .3, 8) + dots(LIZARD, 4, 3, "#e9f2c8", -.2, 9) + rings(LIZARD, 40, 3, INK, 47) + rings(LIZARD, 40, 2, INK, 41), fur("#e6c74a")),
    "sidewinder": snake(fur("#d9b888"), "#f6ead2", blot(SNAKE, 6, 9, "#a87a4c", None, .3), face=line("M24 -4 L-14 6", 4, "#7a5232") + D("M18 -14 L22 -30 L34 -16Z", "#b88e5e")),
    "elf-owl": owl(fur("#a08a74"), "#c9b094", "#d9cbb8", "#f7d03a", freckles([(190, 210, 30), (258, 210, 30)], 4, (.5, -.3), 4, "#8a5a3c")),
    "quail": bird("#8d95a0", "#f0dcae", "#1f1c1e", beak=(INK, 14, 12, .4), legs=("#8a7a68", 32), tail=(46, 16), hood=D("M-30 -44 H14 V-24 H-30Z", "#b05a2c") + line("M-20 -20 C0 -26 20 -26 34 -20 M-30 0 C-12 6 -4 20 0 34", 4, "#ffffff"), crest_=line("M8 -28 C8 -50 18 -58 28 -58", 4, INK) + E(30, -54, 9, 11, INK, 30), wing="#7d7060", bar=line("M-90 14 L-60 22 M-80 2 L-50 8", 4, "#f3e6cc")),
    "addax": hoofed(WHITE, "#f3ece0", twist("i1", [(-6, -24, 8), (-26, -52, 7), (-10, -82, 6), (-34, -110, 4.5), (-22, -140, 1.5)]), twist("i2", [(6, -24, 7), (18, -52, 6), (2, -82, 5), (24, -108, 4), (14, -136, 1.5)]), face=D("M-34 -36 H20 V-14 H-34Z", "#6a4a34") + D("M14 -30 L40 6 L52 -8 V-30Z", "#8a6a50"), tuft="#8a6a50"),
    "peccary": beast(fur("#6a625c"), None, None, (10, 18, .6), 26, 1.12, D("M250 150 L286 150 L276 250 L240 240Z", "#d9d0c0"), nose_="#a08478", tall=14),
    # ---- seashore
    "oystercatcher": bird("#24242a", "#ffffff", beak=("#e8542c", 58, 11, 0), legs=("#e39a94", 52), eye="#d8372c", low=.9),
    "cormorant": bird("#2c3038", None, beak=("#8a8478", 40, 10, .5), legs=(INK, 24), neck=52, tail=(80, 13), wing="#4a4238", hood=D("M44 4 H8 C2 14 0 24 0 40 H44Z", "#f3e6b0"), eye="#2f9a6a"),
    "razorbill": bird("#1f1d22", "#ffffff", beak=(INK, 28, 27, .2), legs=(INK, 20), tail=(48, 13), over=line("M36 -12 L42 14 M10 -14 L32 -10", 3, "#ffffff"), low=1.1),
    "turnstone": bird("#c9742c", "#ffffff", "#ffffff", beak=(INK, 24, 9, 0), legs=("#f08a2c", 32), hood=line("M30 -4 L10 0 L-4 20 M-34 -16 L30 -24", 6, INK), marks=D("M236 200 C250 180 262 150 268 120 L320 120 V190Z", INK), bar=line("M-90 6 L-20 -6", 7, "#2a2224"), big=.9),
    "black-headed-gull": bird("#b9c3cc", "#ffffff", "#5a3a2c", beak=("#b8302c", 28, 10, .1), legs=("#b8302c", 40), hood=D("M-44 -10 L-20 -30 L-10 40 H-44Z", "#ffffff"), tips="#33343a", tail_c="#f4f4f2", low=1.1, over=E(12, -17, 7, 2.500, "#ffffff")),
    # ---- rivers and wetlands
    "mute-swan": bird(WHITE, None, beak=("#f08a34", 32, 22, 0), legs=(INK, 0), neck=100, big=1.12, tail=(38, 15), tail_c="#ffffff", tips="#f3efe6", hood=D("M44 -8 L18 -10 L24 10 H44Z", INK), over=E(26, -11, 6, 6, INK)),
    "canada-goose": bird("#8a7864", "#d9ccb8", "#1f1d20", beak=(INK, 28, 15, 0), legs=(INK, 40), neck=76, big=1.1, tail=(46, 15), tail_c="#1f1d20", marks=D("M262 156 L300 156 L320 40 H262Z", "#1f1d20"), hood=D("M-30 40 C-22 10 -4 -8 6 -4 C8 10 4 30 0 40Z", "#ffffff")),
    "mandarin-duck": bird("#6a3f8a", "#fbf6ea", "#fbf3e0", beak=("#d8302c", 20, 15, 0), legs=("#e8a03a", 0), wing="#e8862c", tips="#2f5a9a", hood=D(CAP, "#2f7a5a") + D("M-44 6 C-20 0 0 8 16 10 L4 40 H-44Z", "#d86a2c"), crest_=D("M8 -30 C-18 -40 -44 -26 -56 0 C-34 -4 -16 -8 0 -14Z", "#b8502c"), over="", marks=line("M262 200 C270 180 276 160 278 140 M272 204 C280 184 286 164 288 144", 5, "#ffffff")),
    "moorhen": bird("#3a3c46", None, beak=("#f0c83a", 22, 13, 0), legs=("#b8c04a", 50), wing="#4a4036", hood=E(30, -10, 14, 11, "#d8302c"), bar=line("M-100 24 L-20 22", 6, "#ffffff"), tail=(42, 14), tail_c="#f4f4f2", big=.92),
    "jacana": bird("#8a4a2a", None, "#241c1e", beak=("#e6b83a", 26, 12, 0), legs=("#7a8a94", 74), hood=E(28, -12, 12, 10, "#5fa8d8"), tips="#d8d44a", tail=(34, 12), big=.86, neck=12),
    "white-stork": bird(WHITE, None, beak=("#e0402c", 70, 14, 0), legs=("#e0402c", 104), neck=56, tips="#1f1d22", tail=(36, 13), tail_c="#1f1d22", big=1.0),
    "great-egret": bird(WHITE, None, beak=("#f2b82c", 52, 11, 0), legs=("#2a2628", 104), neck=96, tail=(48, 12), tail_c="#ffffff", tips="#f4f1ea", big=.92),
    "spoonbill": bird("#f2a0b4", None, "#dfe0c8", beak=("#b8b8a4", 62, 9, 0), legs=("#c8485a", 92), neck=60, wing="#ee7f9c", tips="#e0587c", tail=(38, 13), marks=D("M262 156 L300 156 L320 40 H262Z", "#fbeef0"), over=E(82, 7, 15, 9, "#a8a894")),
    "otter": beast(fur("#7a5a40"), "#d9c2a2", THICK, (8, 8, 0), 2, .82, face=D("M10 4 C30 -4 50 0 62 8 V34 H-20Z", "#d9c2a2"), over=whiskers(38, 8, 26, "#fff6e8")),
    "giant-otter": beast(fur("#5a3c2a"), None, THICK, (7, 7, 0), 2, .86, face=D("M10 10 H70 V40 H-20Z", "#f0e2c0"), over=whiskers(38, 8, 26, "#fff6e8"), marks=E(300, 196, 16, 10, "#f0e2c0")),
    "coypu": beast(fur("#8a5f3a"), None, RAT, (8, 8, 0), 4, 1.0, over=D("M40 18 h12 v10 h-12Z", "#f08a2c") + whiskers(36, 8, 28, "#fff6e8")),
    "anaconda": snake(fur("#6a7038"), "#d9c878", blot(SNAKE, 6, 10, "#24261a", None, .25, 8, 1.1), s=.95),
    # ---- rainforest
    "toucan": bird("#1f1c20", None, beak=("#f0902c", 88, 34, .25), legs=("#5a94c8", 22), hood=D("M44 -8 C16 -12 -6 0 -20 40 H44Z", "#ffffff"), over=E(108, 12, 9, 11, INK, 10) + E(12, -8, 11, 11, "#f0902c") + look(12, -8, 5.8, "#2f6fc0", INK), tail=(68, 16)),
    "quetzal": bird("#1f9a62", "#d8302c", beak=("#f0c83a", 14, 13, .3), legs=("#8a7a68", 16), tail=(210, 9), tail_c="#2fb27a", crest_="".join(at(-2, -20, a, D("M-7 0 L0 -24 L7 0Z", "#2fb27a")) for a in (-60, -30, 0, 30)), wing="#2fae78", tips="#1c2420"),
    "hoatzin": bird("#7a4a2c", "#d99a5a", "#d9a05a", beak=("#8a8478", 20, 16, .3), legs=("#5a4a44", 22), tail=(100, 18), hood=E(14, -6, 18, 14, "#4a94d8"), crest_="".join(at(-6, -20, a, D("M-4 0 L0 -56 L4 0Z", "#c9702c")) for a in (-56, -38, -20, -2, 16)), eye="#d8302c", bar=line("M-80 0 L-40 -6 M-90 12 L-40 10", 4, "#f3dfb4")),
    "cock-of-the-rock": bird("#f0641c", None, beak=("#f0a83a", 10, 10, 0), legs=("#f0a83a", 24), wing="#2a2628", tips="#1c1a1e", tail_c="#2a2628", tail=(48, 18), bar=E(-44, 6, 26, 14, "#c3c8ce"), crest_=E(8, -20, 36, 30, "#f57a2c"), over=line("M-24 -34 C-4 -52 26 -46 36 -22", 3, "#b8421c")),
    "crowned-pigeon": bird("#6f8fb8", None, beak=(INK, 20, 10, 0), legs=("#a8485a", 40), marks=D("M160 240 C200 220 250 200 270 160 L330 170 V260 H160Z", "#7a2f48"), hood=D(MASK, "#24304a"), crest_="".join(at(-2, -20, a, line("M0 0 V-50", 2.5, "#8fb0d8") + "".join(line(f"M0 {-20 - j * 10} l-7 -8 M0 {-20 - j * 10} l7 -8", 2, "#a9c6e8") for j in range(4))) for a in (-60, -40, -20, 0, 20)), bar=E(-54, 0, 24, 10, "#eef2f6"), eye="#c8302c", tail=(90, 18)),
    "bali-myna": bird(WHITE, None, beak=("#c9c08a", 24, 13, 0), legs=("#8a94a0", 34), hood=E(14, -8, 18, 10, "#2f7fd8", -8), crest_="".join(at(-14, -20, a, D("M-5 0 L0 -40 L5 0Z", "#ffffff")) for a in (-86, -66, -46)), tips="#26262c", tail_c="#33333a"),
    "junglefowl": bird("#c9502c", None, "#e08a34", beak=("#c9a060", 18, 13, .3), legs=("#7a8088", 44), tail=(0, 1), wing="#8a2f24", tips="#1f5a4a", marks=D("M112 226 L186 150 L150 140Z", "#e08a34") + D("M200 240 C240 220 262 196 268 176 L320 190 V260 H200Z", "#241c1e"), crest_=D("M-10 -26 L-14 -52 L0 -40 L6 -60 L16 -42 L28 -52 L30 -22Z", "#d8302c"), over=D("M22 16 C34 18 32 40 22 44 C12 40 14 22 22 16Z", "#d8302c") + D("M4 -14 H28 V4 H8Z", "#e0584a") + look(12, -8, 5.8, "#e8902c", INK), behind="".join(line(f"M150 206 C{116 - k * 4} {120 - k * 12} {60 - k * 6} {110 - k * 8} {34 - k * 8 + k * k} {196 - k * 14}", 15, c) for k, c in enumerate(("#1f4a40", "#2f7a62", "#1f4a40", "#3a8f74")))),
    "grey-parrot": bird("#8f98a2", "#b9c0c8", "#a9b2bb", beak=(INK, 20, 30, .6), legs=("#6a6e76", 22), tail_c="#d8302c", tail=(56, 17), hood=E(18, -6, 20, 14, "#f3f4f4"), eye="#f0d85a", marks=freckles(STANDING, 5, (.5, 0), 4, "#7a848e")),
    "tamarin": monkey(fur("#e8902c"), "#a8685a", "long", far(fur("#c9702c")), "".join(at(6, 0, a, D("M-20 -30 L0 -70 L20 -30Z", "#f0a03c" if i % 2 else "#e08024")) for i, a in enumerate(range(-150, 151, 25))), ears=False),
    "squirrel-monkey": monkey(fur("#a8a464"), "#fbf6ea", "long", fur("#e8a83c"), hood=D("M-40 -44 H52 V-22 C30 -30 10 -24 6 -14 C0 -24 -20 -30 -40 -22Z", "#3a3630"), muzzle="#3a3230", tail_marks=D("M40 130 H90 V182 H40Z", INK), belly="#f6efd8", legs_=fur("#d9a448")),
    "howler": monkey(fur("#b0502c"), "#5a3a34", "curl", far(fur("#6a3424")), over=D("M-14 30 C-8 56 20 56 26 30 C16 38 -4 38 -14 30Z", "#8f3c20") + line("M-4 24 Q6 31 17 24", 2.4, INK)),
    "proboscis-monkey": monkey(fur("#c97a44"), "#e6a888", "long", fur("#b0aaa0"), over=D("M0 -2 C-8 14 -8 38 6 42 C20 38 20 14 12 -2Z", "#d98c70") + spots([(2, 36, 2), (10, 36, 2)], INK), belly="#f3e4cc", tail_marks=D("M30 130 H170 V300 H30Z", "#cfc8ba"), legs_=fur("#b0aaa0"), ears=False),
    "crested-macaque": monkey(BLACK, "#4a3f3c", "none", far(BLACK), D("M-12 -36 C-14 -66 4 -84 20 -88 C14 -66 24 -50 28 -34Z", "#24201f"), eye="#d98a2c"),
    "tree-python": snake(fur("#5cb83c"), "#e6e07a", dots(SNAKE, 4, 3, "#ffffff", .5, 6) + stripe(SNAKE, .85, 4, "#3f8fc8"), iris="#e6d24a"),
    "reticulated-python": snake(fur("#b8925c"), "#f0dfae", blot(SNAKE, 6, 11, "#2f241c", "#e0b45a", .2, 6, 1.2) + dots(SNAKE, 6, 4, "#ffffff", -.6, 9), iris="#e8822c"),
    "coral-snake": snake(fur("#d8342c"), None, rings(SNAKE, 12, 5, "#f7d84a", 3) + rings(SNAKE, 12, 3, "#1f1c1e", 4), BLACK, D("M-20 -30 H4 V30 H-20Z", "#f7d84a"), s=.85),
    "king-cobra": snake(fur("#6a6a3c"), "#e6d58a", rings(SNAKE, 9, 2, "#c9b86a", 4), s=1.1),
    "basilisk": lizard(fur("#3faa5c"), "#c8e68a", dots(LIZARD, 5, 3, "#8fe0e0", .3, 9), spikes=D("M150 222 C160 164 200 150 246 196 L240 206Z", "#58c078") + D("M56 262 C80 214 120 206 150 240Z", "#58c078") + line("M170 220 L178 176 M196 208 L202 170 M220 200 L222 182 M84 256 L92 226 M110 248 L116 222", 3, "#2f8a48"), over=D("M-28 -8 C-34 -44 -8 -60 10 -40 C4 -30 6 -24 10 -18Z", "#58c078"), iris="#f0b83a"),
    "coati": beast(fur("#9a6240"), "#e6cba0", ((86, 214, 9), (62, 180, 10), (50, 134, 9), (52, 88, 8), (58, 60, 5)), (9, 9, 0), 40, .84, tail_marks=rings([(86, 214, 9), (62, 180, 10), (50, 134, 9), (52, 88, 8), (58, 60, 5)], 8, 3, "#4a3024"), face=D("M30 -30 H110 V40 H34Z", "#4a3428") + E(20, -20, 9, 5, "#fbf3e4") + E(20, 8, 9, 5, "#fbf3e4"), tall=12),
    "agouti": beast(fur("#a8622c"), "#d99a5a", None, (9, 12, .1), 6, 1.0, freckles(STRIPE3, 7, (.6, .2, -.2), 2.4, "#e8a85c"), tall=22),
    "binturong": beast(fur("#3a3432"), None, THICK, (12, 14, .2), 0, .96, over=whiskers(38, 8, 32, "#ffffff") + line("M-24 -44 L-32 -58 M-16 -46 L-16 -62", 5, INK), face=D("M14 -24 H70 V34 H20Z", "#8a8480")),
    "ocelot": cat(fur("#dfac62"), "#fbf0dc", rings([(74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6)], 6, 3, INK, 4), "".join(at(x, y, r, f'<path d="M-24 -7 C-8 -14 18 -10 24 0 C16 12 -12 12 -24 5Z" fill="#b8803e" stroke="{INK}" stroke-width="5"/>') for x, y, r in [(110, 140, -8), (164, 134, 0), (220, 132, 4), (272, 124, -12), (128, 168, -4), (186, 166, 4), (240, 162, 4)]), legs_dotted(r=5), face=line("M-26 -14 C-10 -24 6 -26 18 -28 M-26 2 L-6 8", 4, INK)),
    "hercules-beetle": beetle(fur("#a8a03c"), fur("#26221e"), spots([(-50, -30, 5), (-10, -38, 6), (30, -26, 4), (-40, 34, 6), (16, 36, 5), (50, 24, 4)], INK), D("M312 156 C360 140 410 150 436 172 C410 164 370 168 330 178Z", "#26221e") + D("M336 172 C366 190 396 190 414 176 C400 200 360 206 330 186Z", "#3a3229")),
    "jewel-beetle": beetle(fur("#2fa86a"), fur("#c9782c"), D("M-96 -26 H96 V-14 H-96Z M-96 14 H96 V26 H-96Z", "#d8503c"), antenna, w=46),
    # ---- savanna
    "vervet": monkey(fur("#a8a07c"), "#2a2626", "long", far(fur("#4a4440")), hood=line("M-22 -16 C-10 -26 24 -26 36 -16", 9, "#fbf6ea"), mane_="".join(at(6, 0, a, D("M-14 -34 L0 -58 L14 -34Z", "#f3eedc")) for a in (-130, -104, -78, 78, 104, 130)), belly="#f3eedc", muzzle="#2a2626"),
    "baboon": monkey(fur("#8a7c50"), "#5a4a40", "long", far(fur("#5a5034")), mane_="".join(at(6, 0, a, D("M-18 -32 L0 -64 L18 -32Z", "#9a8c5c")) for a in range(-140, 141, 28)), over=D("M-14 10 C-16 40 -6 52 6 52 C18 52 28 40 26 10Z", "#4a3c34") + spots([(1, 44, 2.6), (12, 44, 2.6)], "#1c1412") + line("M-6 34 Q6 42 18 34", 2.2, "#1c1412"), ears=False),
    "roller": bird("#4ab0c8", None, "#8fbf9a", beak=(INK, 28, 14, .2), legs=("#b8a04a", 20), tail=(120, 9), tail_c="#2f7ab0", wing="#a8703c", tips="#2f4ab8", marks=D("M226 230 C240 200 256 150 266 116 L330 110 V200Z", "#b87ac8"), hood=D("M44 4 C10 6 -10 12 -44 6 V40 H44Z", "#c99ad8") + D("M34 -10 L-24 -10 L-24 -4 L34 -2Z", INK)),
    "guineafowl": bird("#4a4c58", None, "#4aa0d0", beak=("#c98a5a", 18, 14, .3), legs=("#5a5450", 42), tail=(50, 20), marks=freckles(STANDING[:4], 3, (.75, .45, .1, -.25, -.6), 3, "#ffffff"), crest_=D("M-6 -24 C-10 -44 0 -56 8 -60 C14 -48 18 -36 18 -24Z", "#b8804a"), over=E(20, 24, 7, 12, "#d8303c"), bar=freckles([(-100, 6, 14), (-50, 0, 24), (-10, 0, 20)], 4, (.5, 0, -.5), 3, "#ffffff"), big=.8),
    "crowned-crane": bird("#8f98a4", None, "#1f1c20", beak=("#5a5a60", 26, 12, 0), legs=("#3a3a40", 108), neck=74, wing="#f3efe4", tips="#7a3a24", tail=(60, 15), hood=E(4, 4, 18, 14, "#ffffff") + E(4, 16, 12, 6, "#d8303c"), crest_="".join(at(-8, -16, a, line("M0 0 V-58", 3.4, "#e6b83a")) for a in range(-110, 31, 14)), big=1.2),
    "superb-starling": bird("#2456b0", "#c9702c", "#1f1f2a", beak=(INK, 20, 12, 0), legs=("#3a3438", 38), marks=line("M190 226 C230 210 262 184 284 158", 7, "#ffffff"), eye="#f3e8c0", wing="#2f7ab8", tips="#1f3a7a", bar=spots([(-70, 6, 5), (-52, 14, 5), (-34, 18, 5)], INK), tail=(52, 15), low=.95),
    "oxpecker": bird("#7a6450", "#e6cf9a", beak=("#d8302c", 20, 15, 0), legs=("#4a4440", 24), eye="#d8402c", over=line("M12 -8 m-9 0 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0", 3, "#f3c83a"), tail=(66, 12)),
    "ground-hornbill": bird("#1f1d22", None, beak=("#2c2a30", 62, 22, .4), legs=(INK, 50), hood=E(18, -4, 18, 15, "#d8302c"), over=D("M4 14 C24 12 30 40 16 54 C0 50 -8 30 4 14Z", "#d8302c") + D("M22 -20 C32 -30 46 -22 50 -10 L30 -6Z", "#2c2a30"), tail=(70, 20)),
    "black-mamba": snake(fur("#7a7a70"), "#d9d6c8", dots(SNAKE, 4, 2, "#5a5a52", .3, 6), iris="#33302a", face=line("M50 10 C34 14 16 14 4 12", 6, "#24201f"), s=.95),
    "rainbow-agama": lizard(fur("#3a4a9a"), "#6a78b8", D("M0 200 H150 V300 H0Z", "#3a4a9a") + rings(LIZARD, 9, 3, "#8fa8d8", 4, 30) + D("M60 226 H110 V290 H60Z", "#e8743c"), fur("#e8642c"), iris="#f3d23a"),
    "honey-badger": beast(BLACK, None, ((88, 218, 10), (62, 206, 10), (38, 190, 7)), (4, 4, 0), 4, .98, D("M70 120 H320 V194 C250 176 160 178 80 212Z", "#e6e2d8"), face=D("M-44 -44 H60 V-12 C30 -20 0 -14 -44 0Z", "#e6e2d8"), tail_marks=D("M20 160 H100 V206 L40 196Z", "#e6e2d8")),
    "banded-mongoose": beast(fur("#8a7560"), "#b09a80", ((86, 226, 11), (48, 234, 9), (8, 236, 6), (-20, 234, 3)), (9, 9, 0), 10, .82, bars_(range(120, 256, 15), 164, 226, "#4a382c", 6)),
    "bat-eared-fox": dog(fur("#b09a78"), "#ecdfc4", INK, INK, (20, 58), bushy=14, muzzle="#33291f", inner="#6a5444"),
    "dikdik": hoofed(fur("#a08058"), "#efe2c8", twist("i1", [(-4, -26, 5), (-10, -52, 1.5)]), twist("i2", [(6, -26, 4), (2, -50, 1.5)]), ears=(11, 36), over=E(10, -9, 11, 10, "#f3e6cc") + look(10, -9, 6.5, "#1e120c", INK) + D("M-20 -28 L-14 -50 L-2 -30Z", "#c97a3c") + D("M50 -8 C62 -14 76 -4 74 10 L62 14Z", "#8a6a48"), tail=""),
    # ---- open grassland
    "burrowing-owl": owl(fur("#9a744c"), "#f3e9d2", "#f3e6cc", "#f7d23a", freckles([(200, 190, 20), (224, 220, 36), (250, 190, 20)], 3, (.6, 0, -.6), 4.5, "#8a6238") + spots([(196, 62, 3), (224, 56, 3), (252, 62, 3)], "#ffffff")),
    "prairie-dog": beast(fur("#c9a066"), "#f3e2bc", ((86, 222, 8), (56, 226, 8), (28, 222, 6)), (7, 8, 0), -6, 1.0, tail_marks=D("M10 190 H40 V250 H10Z", INK), tall=-22, s=1.2),
    "hamster": beast(fur("#c98a4a"), "#241c1a", None, (12, 14, 0), -8, 1.08, face=E(10, 18, 26, 12, "#fbf3e4") + E(-20, 6, 12, 10, "#fbf3e4"), marks=E(276, 206, 18, 14, "#fbf3e4"), legs_=fur("#fbf3e4"), tall=-34, s=1.35),
    "ferret": beast(fur("#e6d3ac"), "#f9f0dc", ((86, 226, 8), (48, 232, 8), (12, 226, 6)), (10, 13, .1), 2, .74, tail_marks=D("M-10 200 H46 V260 H-10Z", INK), face=D("M2 -24 H44 L38 8 H4Z", "#33261f") + E(48, 10, 14, 12, "#fbf6ea"), legs_=fur("#3a2c24")),
    "pallas-cat": cat(fur("#b8ad98"), "#efe8da", rings([(74, 146, 14), (42, 176, 14), (30, 216, 12), (14, 238, 10)], 8, 3, "#3a342e", 4), bars_((120, 146, 172), 118, 170, "#7a7060", 4), face=freckles([(-30, -26, 14), (10, -34, 14)], 5, (.3, -.6), 3, "#3a342e") + line("M20 6 L-20 14 M24 14 L-14 26", 4, "#3a342e"), tail_joints=((74, 146, 14), (42, 176, 14), (30, 216, 12), (14, 238, 10)), iris="#c9c24a"),
    "hoopoe": bird("#e0a070", "#f3dcc4", beak=("#4a4448", 60, 9, .5), legs=("#8a8088", 28), wing="#26242a", tips="#1c1a1e", bar=line("M-24 -20 L-34 22 M-52 -20 L-62 20 M-80 -12 L-88 12", 8, "#ffffff"), crest_="".join(at(-4, -18, a, D("M-7 0 L-6 -44 H6 L7 0Z", "#e08a4a") + D("M-6 -44 L0 -58 L6 -44Z", INK)) for a in (-100, -76, -52, -28, -4)), tail_c="#26242a"),
    "bustard": bird("#c98a4a", "#ffffff", "#a9b2ba", beak=("#8a8a80", 24, 14, .1), legs=("#8a7a5a", 74), neck=48, marks=D("M262 130 L300 130 L320 190 H240Z", "#b0602c"), bar=bars_(range(-90, -6, 16), -14, 18, "#33261c", 4), over=line("M34 10 C20 18 0 22 -22 18", 4, "#ffffff"), tail=(70, 22), big=1.1, low=1.0),
    "skylark": bird("#b8956a", "#f3e6cc", beak=("#8a7258", 18, 11, 0), legs=("#c99a7a", 36), marks=freckles(STANDING[2:], 5, (.2, -.2), 3, "#5a402c"), crest_=D("M-24 -18 C-26 -40 -10 -48 4 -46 L16 -26Z", "#a07c54"), bar=line("M-90 8 L-30 -2 M-84 18 L-30 12", 4, "#6a4c34"), hood=line("M-10 -20 L30 -18", 4, "#f3e6cc")),
    "prairie-chicken": bird("#a88458", None, beak=("#8a7258", 14, 13, .4), legs=("#d9a04a", 26), marks=bars_(range(130, 290, 16), 120, 240, "#4a3424", 6), over=E(8, 34, 16, 14, "#f0902c") + E(10, -22, 10, 4, "#f0b02c"), crest_=D("M-10 -20 L-24 -60 L-2 -56 L10 -26Z", "#4a3424"), tail=(48, 20), tail_c="#33241c"),
    "corn-snake": snake(fur("#e08a44"), "#fbf0dc", blot(SNAKE, 6, 9, "#5a2418", "#c8402c", .2), s=.9),
    "cavy": beast(fur("#8a7458"), "#c9b490", None, (13, 11, 0), -12, 1.04, freckles(STRIPE3, 7, (.6, .2, -.2), 2.4, "#c9b088"), tall=-32, s=1.4),
    # ---- northern forest and garden
    "chipmunk": beast(fur("#b87440"), "#f6ead2", ((86, 218, 9), (60, 194, 12), (40, 156, 13), (34, 122, 8)), (9, 11, .1), -2, .9, stripe(STRIPE3, .72, 7, "#2f221a") + stripe(STRIPE3, .48, 7, "#fbf3e0") + stripe(STRIPE3, .24, 7, "#2f221a"), face=line("M-34 -14 L46 -14", 4, "#2f221a") + line("M-34 0 L44 2", 5, "#fbf3e0"), tall=-20, s=1.25),
    "pine-marten": beast(fur("#6a4630"), None, THICK, (13, 17, .2), 6, .8, marks=E(296, 206, 22, 24, "#f3dc9c")),
    "wild-turkey": bird("#5a3f2f", None, "#7aa8c8", beak=("#d9c08a", 20, 13, .4), legs=("#c98a80", 58), neck=26, tail=(0, 1), wing="#7a5a40", tips="#d9ccb4", bar=bars_(range(-96, -10, 14), -14, 18, "#3a2a20", 4), over=D("M18 12 C32 16 30 48 20 56 C8 48 8 24 18 12Z", "#d8303c") + D("M30 -4 C44 0 42 26 36 30 C30 22 28 8 30 -4Z", "#d8303c"), behind="".join(at(150, 190, a, D("M-15 0 L-17 -118 C-10 -132 10 -132 17 -118 L15 0Z", "#8a5a34" if i % 2 else "#a06c40") + D("M-17 -106 H17 V-96 H-17Z", INK) + D("M-17 -118 C-10 -132 10 -132 17 -118Z", "#e6d3ac")) for i, a in enumerate(range(-120, 41, 16)))),
    "cardinal": bird("#d8302c", None, beak=("#f0803a", 20, 22, .2), legs=("#a8685a", 28), hood=D("M44 -14 L10 -16 L8 30 H44Z", INK), crest_=D("M-28 -14 C-30 -44 -18 -64 -8 -72 C2 -54 20 -40 26 -24Z", "#c8282a"), tail=(92, 14)),
    "bald-eagle": bird("#4a3426", None, "#ffffff", beak=("#f5b82c", 34, 27, .6), legs=("#f0b02c", 26), tail_c="#ffffff", tail=(70, 20), marks=D("M250 140 C264 128 280 110 290 60 H330 V150 C300 150 270 160 250 140Z", "#ffffff"), wing="#5a4030", tips="#33241a", eye="#f0d23a", over=line("M4 -18 L24 -14", 4, "#d9d3c8")),
    "crossbill": bird("#c8402c", None, beak=("#6a5a50", 24, 19, .8), legs=("#6a5048", 26), wing="#5a3c34", tips="#3a2a26", over=D("M30 12 L50 4 L44 16Z", "#4a3c36")),
    "magpie": bird("#1f1e26", "#ffffff", beak=(INK, 28, 15, .1), legs=(INK, 38), tail=(140, 13), tail_c="#1f5a5a", wing="#24457a", tips="#1f3a5a", bar=E(-22, -4, 24, 15, "#ffffff"), low=.95),
    "capercaillie": bird("#33333c", None, beak=("#efe3b8", 24, 20, .5), legs=("#4a4448", 30), wing="#5a4030", marks=D("M226 220 C240 190 262 170 272 140 L320 150 V220Z", "#1f6a5a"), over=D("M4 -24 C12 -32 24 -28 26 -20Z", "#e0302c") + D("M4 22 L0 50 L14 36 L20 52 L26 22Z", "#24242c"), tail=(0, 1), behind="".join(at(148, 196, a, D("M-13 0 L-15 -104 C-8 -112 8 -112 15 -104 L13 0Z", "#2a2a32" if i % 2 else "#3a3a44") + spots([(0, -84, 4)], "#ffffff")) for i, a in enumerate(range(-110, 31, 14)))),
    "waxwing": bird("#c9a088", "#e0c8b0", beak=(INK, 14, 12, .1), legs=(INK, 24), hood=D("M40 -18 L-30 -20 L-26 -4 L10 0 L40 0Z", INK), crest_=D("M-10 -26 C-30 -44 -52 -36 -56 -24 C-40 -20 -30 -12 -20 -8Z", "#b8806a"), wing="#8f8a90", tips="#26242a", bar=line("M-104 14 L-84 14 M-92 4 L-74 4", 6, "#f3d23a") + spots([(-60, 16, 4), (-50, 20, 4)], "#d8302c"), tail_c="#4a4650", tail=(58, 14)),
    "bullfinch": bird("#8f98a4", "#e8604c", beak=(INK, 16, 20, .3), legs=("#6a5048", 26), hood=D("M-20 -44 H44 V20 H22 V-8 C10 -16 -6 -18 -26 -14Z", INK) + D("M-44 2 C-20 0 6 2 20 8 V40 H-44Z", "#e8604c"), wing="#4a4a54", tips="#1f1d22", bar=line("M-50 -18 L-62 20", 8, "#ffffff"), low=1.25, big=.96),
    "raven": bird("#24232c", None, beak=(INK, 38, 23, .3), legs=(INK, 36), wing="#2f2e3a", over=line("M-6 28 l-4 14 M6 30 l0 14 M16 28 l4 12", 5, "#1c1b22")),
    "tawny-owl": owl(fur("#9a6c44"), "#d9bd94", "#e6d0ac", "#241810", bars_((196, 210, 224, 238, 252), 166, 250, "#6a452a", 4), ring="#5a3a24"),
    "grey-squirrel": beast(fur("#9a958c"), "#ffffff", BUSHY, (10, 15, .3), 0, .9, tail_marks=line("M34 110 C30 150 44 190 80 214", 10, "#c9c4ba"), tall=-14, s=1.2),
    "sika": hoofed(fur("#b0703c"), "#f3e4cc", antler(-4, .9), antler(8, .9, "#8a6a48"), marks=freckles([(88, 150, 27), (134, 146, 39), (190, 146, 41), (242, 144, 39)], 6, (.65, .3, -.05), 5, "#fbf3e4", 1.0), tail=E(60, 146, 13, 18, "#ffffff")),
    "roe-deer": hoofed(fur("#b8743c"), "#ecd0a4", curved("i1", [(-6, -24, 6), (-10, -52, 5), (-18, -70, 1.5)], ("#a8845c", "#7a5c3e", "#5a4028")) + line("M-10 -52 L2 -66", 5, "#7a5c3e"), curved("i2", [(6, -24, 5), (6, -52, 4), (0, -70, 1.5)], ("#8a6a48", "#6a4c30", "#4a3420")), face=D("M44 -20 H80 V30 H50Z", "#33241c") + E(48, 18, 10, 7, "#ffffff"), tail=E(62, 146, 11, 17, "#fbf6ea")),
    "adder": snake(fur("#b0a48c"), None, blot(SNAKE, 4, 8, "#2f2822", None, .25, 5, 1.5), face=line("M-14 -10 L10 0 M-14 8 L10 0", 5, "#2f2822"), iris="#d8402c", s=.95),
    "fire-salamander": lizard(BLACK, None, dots(LIZARD, 9, 10, "#f7cf2a", .35, 5, None, 1.6) + dots(LIZARD, 11, 7, "#f7cf2a", -.25, 10, None, 1.4), face=E(12, -10, 18, 12, "#f7cf2a") + E(-20, 6, 10, 8, "#f7cf2a"), nail=None, iris="#1c1412"),
    "blackbird": bird("#242228", None, beak=("#f5a52a", 28, 13, 0), legs=("#5a4a40", 36), tail=(92, 15), over=line("M12 -8 m-8.500 0 a8.500 8.500 0 1 0 17 0 a8.500 8.500 0 1 0 -17 0", 3, "#f5a52a")),
    "blue-tit": bird("#7aa84a", "#f7dc4a", "#ffffff", beak=(INK, 12, 11, 0), legs=("#5a6a80", 28), wing="#4a86c8", tips="#2f5a9a", tail_c="#4a86c8", hood=D("M-24 -44 H30 V-22 C10 -28 -8 -26 -24 -18Z", "#3f8fdc") + line("M36 -8 L-34 -8", 5, "#24304a") + D("M20 16 H44 V44 H6Z", "#24304a"), tail=(54, 14), bar=line("M-34 -20 L-46 18", 7, "#ffffff"), low=1.0),
    "wren": bird("#9a6a42", "#d9b88c", beak=("#6a5040", 20, 9, .2), legs=("#b8866a", 32), tail=(0, 1), marks=bars_(range(130, 240, 14), 150, 230, "#6a452c", 3), hood=line("M34 -18 L-28 -18", 5, "#ecd9b8"), bar=bars_(range(-96, -10, 13), -14, 16, "#5a3a26", 4), behind=at(134, 196, 0, "".join(at(0, 0, -112 + k * 9, D("M0 -5 L52 -8 V8 L0 5Z", "#8a5c38" if k % 2 else "#6a452c")) for k in range(4)))),
    "mole": beast(fur("#3a363c"), None, STUB, (1, 1, 0), 24, 1.04, nose_="#e89a94", legs_=fur("#e0a498"), eye="#1a1416", tall=-38, s=1.15),
    "stag-beetle": beetle(fur("#6a3424"), fur("#26201e"), "", D("M348 148 C376 116 414 114 436 140 C420 132 408 136 402 146 L390 134 C378 138 366 150 356 160Z", "#8a3f28") + D("M348 184 C376 216 414 218 436 192 C420 200 408 196 402 186 L390 198 C378 194 366 182 356 172Z", "#8a3f28")),
    "rose-chafer": beetle(fur("#3f9a4c"), fur("#2f8a48"), line("M-30 -40 l10 6 M10 -44 l12 4 M-10 42 l12 -4 M34 34 l8 -6", 3, "#e9f2d8"), antenna, w=68),
}
DRAWN |= SMALL
