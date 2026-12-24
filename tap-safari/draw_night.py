"""A fourth set of animals, for the night, the cave and thin places: bats, soaring birds, moths, frogs, tortoises, spiders, crickets and dragonflies, one tool per body type; and the scenery of the night and the cave."""
from draw_small import *  # noqa: F403 -- first, it puts the card tools on the path
from draw_small import BUSHY, CAP, D, E, INK, LIZARD, RAT, SNAKE, STRIPE3, THICK, WHITE, antenna, bars_, beast, beetle, bird, blot, bug_legs, cat, curved, dog, dots, freckles, hoofed, lizard, monkey, oval, owl, shine, snake, stripe  # noqa: F401
from draw import SCENERY, bole
from _bug import glass


def both(half):
    return f'<g id="half">{half}</g><use href="#half" transform="scale(-1 1)"/>'


def muzzle(coat, ears, skin, face="", nose_="#3a2622", eye=4.5, iris="#17100c", dogface=False, tip=.7):
    """A bat's head from the front, its middle at (0, 0). ears = width, height."""
    w, h = ears
    snout = (E(0, 14, 17, 14, mix(coat[1], "#fff6e8", .3)) + E(0, 8, 7, 5, nose_) + line("M0 12 V18 M-9 20 Q0 26 9 20", 2.2, INK)) if dogface else (E(0, 12, 15, 9, skin) + E(-4, 10, 2, 2.4, nose_) + E(4, 10, 2, 2.4, nose_) + line("M-11 21 Q0 28 11 21", 2.2, INK))
    return (ear("e1", -21, -20, -24, w, h, coat, skin, tip) + ear("e2", 21, -20, 24, w, h, coat, skin, tip) + shaded("head", "M0 -36 C26 -36 40 -18 38 2 C36 24 18 36 0 36 C-18 36 -36 24 -38 2 C-40 -18 -26 -36 0 -36Z", *coat, face) + snout
            + "".join(E(k * 18, -7, eye + 1.5, eye + 1.5, INK) + E(k * 18, -7, eye, eye, iris) + E(k * 18, -7, eye * .55, eye * .6, INK) + E(k * 18 + 1.5, -9, eye * .3, eye * .3, "#ffffff") for k in (-1, 1)))


def bat(coat, wing, belly=None, ears=(14, 34), skin="#c98f84", marks="", bones=None, tail=0, s=1.0, **head):
    """A bat flying towards you, wings open."""
    bone = bones or mix(wing, "#fff6e8", .25)
    half = (shaded("w", "M12 -16 C40 -52 72 -84 104 -94 C146 -88 184 -58 208 -6 C184 -14 166 -8 158 12 C140 -2 118 2 108 24 C90 12 68 18 60 42 C46 36 30 40 16 56Z", *fur(wing), line("M104 -94 C128 -66 148 -30 158 12 M104 -94 C112 -58 114 -16 108 24 M104 -94 C88 -54 70 -4 60 42", 3, bone))
            + D(tube((14, -12, 9), (62, -48, 6), (104, -94, 4)), mix(coat[1], INK, .15)) + D(tube((104, -94, 4), (162, -68, 3), (208, -6, 1)), bone) + line("M104 -94 l4 -14", 5, bone) + line("M12 62 L18 82 M18 82 l-5 7 M18 82 l5 7", 4, mix(wing, INK, .2)))
    return at(224, 160, 0, (line(f"M0 60 V{74 + tail}", 5, wing) if tail else "") + both(half) + shaded("body", "M0 -34 C28 -34 34 0 30 28 C24 58 10 72 0 74 C-10 72 -24 58 -30 28 C-34 0 -28 -34 0 -34Z", *coat, (E(0, 34, 19, 34, belly) if belly else "") + marks)
              + at(0, -46, 0, muzzle(coat, ears, skin, **head)), s)


def roost(coat, wing, ears=(12, 20), skin="#8a6a5c", **head):
    """A bat hanging by its feet, wrapped in its wings."""
    half = shaded("w", "M0 60 C-30 58 -54 90 -56 140 C-58 190 -34 226 4 236 C10 180 12 110 0 60Z", *fur(wing), line("M-22 74 C-44 120 -42 180 -12 226 M-8 66 C-20 120 -18 180 2 230", 3, mix(wing, "#fff6e8", .3)))
    return (line("M210 66 V34 M238 66 V34", 7, wing) + line("M203 32 q7 -10 14 0 M231 32 q7 -10 14 0", 5, wing) + at(224, 0, 0, shaded("body", "M0 54 C30 54 44 100 42 150 C40 200 20 232 0 232 C-20 232 -40 200 -42 150 C-44 100 -30 54 0 54Z", *coat)
            + both(half)) + at(224, 250, 180, muzzle(coat, ears, skin, **head), 1.15))


def flier(back, body=None, head=None, beak=("#d9b050", 20, 16, .5), tips="#2a2428", quill=None, wing="broad", tail=(62, 5, 0), tail_c=None, marks="", chest="", hood="", over="", eye="#2a1810", cap=.8, neck=0, bar=""):
    """A bird soaring with open wings, its head turned to the right. wing = broad (fingers at the end) or long (narrow, pointed). tail = length, feathers, how much longer the outer (+) or middle (-) ones are.
    `marks` lie on the wing, `chest` on the body, `hood` on the head."""
    tone, body, quill = fur(back), fur(body or back), quill or mix(back, INK, .3)
    head_, tail_c = fur(head) if head else body, tail_c or quill
    plume = lambda n, w, c: D(f"M0 {-w} C{n * .4:.0f} {-w * 1.3:.1f} {n * .85:.0f} {-w * .9:.1f} {n} 0 C{n * .85:.0f} {w * .9:.1f} {n * .4:.0f} {w * 1.3:.1f} 0 {w}Z", c)  # noqa: E731
    if wing == "broad":
        half = ("".join(at(132, -58, -34 + i * 19, plume(80 - abs(i - 2) * 5, 8, tips if i % 2 else mix(tips, "#ffffff", .1))) for i in range(6)) + "".join(at(18 + i * 17, -22 - i * 5, 82 - i * 3, plume(56, 12, quill if i % 2 else mix(quill, "#ffffff", .1))) for i in range(8))
                + shaded("w", "M0 -34 C36 -74 92 -92 148 -68 C154 -52 144 -40 122 -34 C82 -20 40 0 4 16Z", *tone, marks))
    else:
        half = shaded("w", "M0 -32 C40 -66 88 -72 122 -62 C164 -50 200 -18 218 20 C182 -4 152 -16 118 -18 C76 -16 38 0 4 18Z", *tone, D("M20 40 C70 -8 120 -30 220 20 L222 60 H20Z", quill) + D("M158 -90 H230 V40 H166 C168 0 166 -40 158 -90Z", tips) + marks)
    length, n, fork = tail
    fan = "".join(at(0, 48, 90 + (i - (n - 1) / 2) * 11, plume(length + fork * abs(i - (n - 1) / 2) / max((n - 1) / 2, 1), 9, tail_c if i % 2 else mix(tail_c, "#ffffff", .12))) for i in range(n))
    return at(224, 170, 0, fan + both(half) + bar + shaded("body", tube((0, -46 - neck, 13), (0, -16, 22), (0, 24, 19), (0, 58, 9)), *body, chest)
              + at(2, -62 - neck, 0, bill("b", 24, 3, 4, beak[1] + 8, beak[2] * 1.2, fur(beak[0]), beak[3]) + shaded("head", "M-34 6 C-36 -24 -12 -36 10 -32 C30 -28 38 -8 32 8 C22 28 -26 32 -34 6Z", *head_, hood) + look(12, -8, 5.8, eye, "#8a8078" if int(head_[1][1:3], 16) < 72 else INK) + over, cap))


WINGS = {"butterfly": ("M8 -34 C30 -92 100 -128 152 -114 C168 -104 158 -70 140 -40 C126 -12 60 -2 10 -4Z", "M8 -12 C50 -14 104 -12 124 14 C134 44 108 84 74 92 C42 92 18 50 6 18Z"),
         "moth": ("M10 -40 C40 -88 104 -120 172 -110 C184 -104 178 -80 168 -52 C152 -14 90 0 12 -4Z", "M8 -12 C60 -12 112 -8 132 18 C134 50 108 90 76 98 C46 96 22 60 8 20Z"),
         "tailed": ("M10 -40 C40 -88 104 -116 166 -98 C160 -80 150 -62 140 -42 C120 -10 70 0 12 -4Z", "M8 -12 C60 -12 100 -2 106 24 C104 50 84 62 82 92 C80 122 98 140 88 150 C70 156 56 130 52 98 C46 62 20 42 6 18Z"),
         "hawk": ("M10 -40 C56 -72 130 -94 196 -84 C182 -50 110 -12 14 -4Z", "M8 -16 C50 -16 92 -8 108 10 C94 38 44 40 8 16Z"),
         "long": ("M8 -34 C50 -78 130 -96 186 -76 C190 -56 150 -34 116 -22 C80 -10 40 -4 10 -4Z", "M8 -12 C50 -14 100 -6 116 12 C116 36 90 56 62 60 C36 56 16 36 6 16Z")}
spot = lambda x, y, *rings_: "".join(E(x, y, r, r, c) for r, c in rings_)  # noqa: E731 -- an eyespot, biggest ring first


def moth(fore, hind, body, on_fore="", on_hind="", kind="moth", fat=1.0, feathery=True, stripes="", s=1.0):
    """A moth or butterfly from above. `on_fore` and `on_hind` mark the right wings; the left ones mirror them."""
    a, b = WINGS[kind]
    feel = line("M6 -62 C14 -84 28 -92 46 -98", 4, body) + (line("M14 -78 l-7 -6 M14 -78 l12 2 M24 -88 l-5 -9 M24 -88 l12 4 M35 -94 l-2 -9 M35 -94 l10 6", 3, body) if feathery else E(46, -98, 5, 4, body))
    points = [(0, -44, 13 * fat), (0, -12, 15 * fat), (0, 24, 12 * fat), (0, 62, 4)]
    return at(224, 172, 0, both(shaded("hind", b, *fur(hind), on_hind) + shaded("fore", a, *fur(fore), on_fore) + feel) + shaded("body", tube(*points), *fur(body), stripes) + E(0, -62, 10, 9, mix(body, INK, .15)), s)


def frog(coat, belly, marks="", iris="#e0a030", legs_=None, pads=None, warty="", face="", plump=1.0, eye=1.0, over="", s=1.0):
    """A frog or toad sitting; `pads` colours the round finger tips of tree frogs."""
    leg_ = legs_ or coat
    toes = lambda x, y, c: "".join(line(f"M{x} {y} l{dx} {dy}", 6, c[1]) + E(x + dx, y + dy, 5.5 if pads else 3.5, 5 if pads else 3, pads or c[2]) for dx, dy in ((-4, 13), (12, 13), (27, 9)))  # noqa: E731
    return at(0, 0, 0, shaded("af", tube((302, 216, 14), (322, 246, 10), (316, 278, 8)), *far(leg_)) + toes(316, 280, far(leg_))
              + at(0, 256 - 256 * plump, 0, shaded("body", "M72 252 C62 206 116 158 188 136 C226 104 300 100 336 128 C362 146 366 172 346 190 C328 208 322 236 298 256 C240 280 120 282 72 252Z", *coat, D("M60 256 C130 262 236 246 262 214 C284 188 320 184 372 168 V300 H60Z", belly) + marks), 1, plump)
              + at(292, 116 + 24 * (1 - plump) * 4, 0, E(0, 2, 26 * eye, 24 * eye, coat[1]) + E(0, 1, 19 * eye, 17 * eye, coat[0]) + look(3, 0, 13 * eye, iris, INK)) + line("M356 164 C330 178 300 180 266 172", 3, mix(coat[2], INK, .3)) + E(345, 145, 2.5, 2.5, INK) + face
              + shaded("h2", tube((92, 262, 9), (150, 280, 11), (196, 284, 8)), *leg_) + toes(196, 280, leg_) + shaded("h", "M78 256 C80 214 130 196 176 208 C204 218 200 246 176 260 C146 278 92 282 78 256Z", *leg_, warty)
              + shaded("a", tube((264, 214, 17), (280, 248, 12), (268, 280, 9)), *leg_) + toes(268, 282, leg_) + over, s)


def turtle(skin, shell, scutes="", high=110, rim=None, belly="#c9b888", marks="", face="", eye="#3a2c1c", s=1.0):
    """A tortoise walking; `scutes` colours the shell, `high` is the height of the dome."""
    top, foot = 214 - high * 1.28, lambda n, x, w, c: shaded(n, tube((x - 6, 214, w), (x, 252, w * .8), (x - 2, 284, w * .78)), *c, marks) + "".join(E(x - 12 + i * 10, 294, 4, 5, "#4a4034") for i in range(3))  # noqa: E731
    seams = line(f"M150 {214 - high * .84:.0f} L170 {214 - high * .42:.0f} L142 214 M170 {214 - high * .42:.0f} L238 {214 - high * .42:.0f} L262 214 M238 {214 - high * .42:.0f} L254 {214 - high * .84:.0f}", 4, mix(shell, INK, .5))
    return at(0, 0, 0, foot("hf", 132, 20, far(skin)) + foot("af", 288, 19, far(skin)) + D("M84 214 C66 218 56 230 52 242 C68 240 82 232 92 224Z", skin[1])
              + shaded("neck", tube((286, 208, 19), (324, 192, 15), (350, 170, 14)), *skin, marks) + D("M90 206 H308 C304 232 262 240 198 240 C132 240 94 232 90 206Z", belly)
              + shaded("shell", f"M78 218 C74 {top + 26:.0f} 130 {top:.0f} 198 {top:.0f} C268 {top:.0f} 316 {top + 26:.0f} 318 218 C260 230 140 230 78 218Z", *fur(shell), scutes + seams + line("M70 210 C140 224 260 224 326 210", 13, rim or mix(shell, INK, .2)))
              + foot("h", 106, 25, skin) + foot("a", 258, 23, skin)
              + at(362, 158, 0, shaded("head", "M-20 -8 C-8 -28 20 -28 36 -14 C46 -4 44 12 30 16 C10 22 -12 20 -20 12Z", *skin, face + marks) + line("M40 4 C28 6 18 6 8 10", 2.4, INK) + look(16, -8, 5.5, eye, INK)), s)


def spider(coat, legs_=None, marks="", front=None, bands="", big=1.0, on_front="", hairy=0, thin=11, reach=1.0, s=1.0):
    """A spider from above, walking right. `big` is the size of its round back part."""
    leg_, front = fur(legs_) if legs_ else coat, front or coat
    rows = [[(258, 166 + k * 14), (258 + a * .55 * reach, 166 + k * b), (258 + a * reach, 166 + k * c)] for k in (-1, 1) for a, b, c in ((104, 84 * reach, 66 * reach), (44, 106 * reach, 134 * reach), (-40, 106 * reach, 136 * reach), (-120, 82 * reach, 108 * reach))]
    ring = "".join(E(p[1][0], p[1][1], thin * .8, thin * .8, bands) + E((p[1][0] + p[2][0]) / 2, (p[1][1] + p[2][1]) / 2, thin * .55, thin * .55, bands) for p in rows) if bands else ""
    hair = "".join(at(166 + 62 * big * cos(a / 10), 166 + 52 * big * sin(a / 10), a * 5.73, line("M-4 0 L10 0", 3, coat[2])) for a in range(0, 63, 3)) if hairy else ""
    return at(0, 0, 0, bug_legs(rows, thin, leg_) + ring + line("M292 154 L322 146 M292 178 L322 186", 9, leg_[1]) + hair + oval("back", 166, 166, 62 * big, 50 * big, coat, marks) + oval("front", 258, 166, 40, 33, front, on_front)
              + "".join(E(290 - i * 5, 166 + k * (5 + i * 7), 3.5 - i * .5, 3.5 - i * .5, INK) for k in (-1, 1) for i in (0, 1)), s)


def cricket(coat, wing=None, marks="", humped=0, feel=130, leg_marks="", over="", back_leg=1.0, tail=""):
    """A cricket from the side: big jumping legs and long feelers."""
    knee = 150 - 40 * back_leg
    body = [(96, 226, 12), (150, 214 - humped, 26), (216, 206 - humped, 31), (270, 204 - humped * .4, 26)]
    small = lambda x, dx, c: bug_legs([[(x, 222), (x + dx, 238), (x + dx * 1.5, 290)]], 9, c)  # noqa: E731
    return (tail + line(f"M318 186 C{330 + feel * .3:.0f} {130 - feel * .2:.0f} {330 + feel * .6:.0f} {110 - feel * .2:.0f} {330 + feel * .72:.0f} {150 - feel * .1:.0f} M314 182 C312 {130 - feel * .2:.0f} 290 {90 - feel * .2:.0f} {290 - feel * .5:.0f} {80 - feel * .1:.0f}", 3.5, coat[2])
            + small(264, 24, far(coat)) + small(226, -18, far(coat)) + bug_legs([[(180, 214), (112, knee + 6), (74, 290)]], 14, far(coat)) + shaded("body", tube(*body), *coat, marks)
            + (shaded("wing", f"M262 176 C200 160 110 176 52 214 C110 224 210 222 266 206Z", *fur(wing), line("M250 190 C190 180 130 190 80 210", 3, mix(wing, INK, .25))) if wing else "")
            + shaded("collar", "M250 172 C274 164 296 172 300 190 C300 214 284 230 262 230 C248 214 244 190 250 172Z", *coat) + shaded("head", "M288 178 C306 168 330 180 330 204 C328 226 310 236 296 228 C284 214 282 192 288 178Z", *coat) + E(314, 192, 7, 9, INK) + E(312, 189, 2, 2.5, "#ffffff")
            + small(270, 30, coat) + small(232, 8, coat) + shaded("thigh", tube((194, 220, 17), (150, (220 + knee) / 2, 14), (106, knee, 6)), *coat, leg_marks) + bug_legs([[(106, knee), (76, 230), (52, 290)]], 9, coat) + over)


def dragonfly(body, chest, wing="#ffffff", ink="#5f7a94", on_wing="", eyes="#7a3a2c", narrow=False, marks="", opacity=.7):
    """A dragonfly seen from above, flying to the right."""
    a, b = ("M10 -36 C50 -76 110 -104 150 -96 C160 -84 150 -64 126 -50 C90 -32 50 -24 12 -26Z", "M10 -24 C50 -34 110 -34 140 -14 C146 0 130 14 104 14 C66 10 36 0 12 -12Z") if narrow else ("M12 -40 C60 -64 130 -78 178 -66 C190 -58 184 -46 168 -42 C120 -26 60 -20 14 -26Z", "M12 -24 C60 -26 126 -16 166 4 C176 14 168 24 152 24 C104 26 44 16 14 -8Z")
    half = glass(a, "M16 -34 C70 -52 120 -66 150 -70 M60 -50 L64 -30", wing, ink, opacity) + glass(b, "M16 -20 C70 -14 110 -4 140 4 M60 -22 L56 6", wing, ink, opacity) + on_wing + E(8, -64, 11, 12, eyes)
    return at(260, 166, 90, both(half) + shaded("tail", tube((0, -8, 11), (0, 20, 8), (0, 90, 7), (0, 156, 6)), *fur(body), marks + line(" ".join(f"M-14 {y} h28" for y in range(22, 150, 22)), 2.5, mix(body, INK, .4))) + shaded("chest", tube((0, -44, 14), (0, -28, 18), (0, -8, 13)), *fur(chest)), .98)


def big_eyes(iris, r=15, skin=None):
    """The big round eyes of a night animal, on a monkey's head."""
    return "".join((E(6 + k * 18, -4, r + 5, r + 6, skin) if skin else "") + E(6 + k * 18, -4, r + 1.5, r + 1.5, INK) + E(6 + k * 18, -4, r, r, iris) + E(6 + k * 18, -4, r * .45, r * .55, INK) + E(3 + k * 18, -9, r * .22, r * .22, "#ffffff") for k in (-1, 1))


def tall_ears(coat, w, h, inner="#d9a592", rot=28):
    return ear("e1", -24, -16, -rot, w, h, coat, inner, .3) + ear("e2", 36, -16, rot, w, h, coat, inner, .3)


def chest_dots(rows, r, c):
    return freckles([(x, y, w) for x, y, w in rows], 4, (.6, .1, -.4), r, c)


rays = lambda c: line("M116 176 L140 150 M112 188 L146 176 M116 200 L146 200 M206 116 V96 M190 118 L176 98 M222 118 L238 98 M204 200 L188 176 M204 200 V170 M204 200 L222 176 M286 176 L262 152 M290 190 L262 178 M288 202 L262 202", 6, c)  # noqa: E731 -- the stars on a tortoise shell
veins = lambda c, w=4: line("M12 -20 C60 -50 110 -80 150 -100 M12 -14 C60 -30 110 -46 146 -56 M60 -44 C70 -70 90 -94 110 -112", w, c)  # noqa: E731

NIGHT = {
    # ---- bats
    "free-tailed-bat": bat(fur("#7a6456"), "#5c4c48", "#a08a78", (17, 22), "#9a7a6c", tail=22, tip=.1),
    "bumblebee-bat": bat(fur("#a8806a"), "#7a5c50", "#c9a890", (13, 34), "#e0a898", s=.8),
    "egyptian-bat": roost(fur("#b08a5e"), "#5a4438", dogface=True, eye=8, iris="#c98a3a"),
    "ghost-bat": bat(fur("#cfc9c4"), "#b8a49c", "#f3efe9", (18, 54), "#e6b8ac", eye=6),
    "little-brown-bat": bat(fur("#8a5a34"), "#5a4034", "#c99a6a", (11, 26), "#6a4a3c"),
    "big-eared-bat": bat(fur("#a0805c"), "#8a6a58", "#e0c8a4", (16, 78), "#e0b09a", tip=.4),
    "long-eared-bat": roost(fur("#b89468"), "#8a6c54", (14, 62), "#e6b8a0", tip=.4, eye=6),
    "spotted-bat": bat(BLACK, "#a87a6c", "#ffffff", (17, 72), "#eab0a4", E(-15, -8, 9, 12, "#ffffff") + E(15, -8, 9, 12, "#ffffff"), tip=.4),
    "white-bat": roost(WHITE, "#f3e6cc", (15, 22), "#f2b23c", nose_="#d8842c", eye=5),
    "bulldog-bat": bat(fur("#d9863c"), "#6a4c40", "#f0c088", (12, 32), "#c98a6c", s=1.02),
    "straw-bat": bat(fur("#d9b04e"), "#4a3a34", "#e6c878", (11, 20), "#5a443a", dogface=True, eye=8, iris="#b8662c", tip=.2),
    "pipistrelle": bat(fur("#7a4e34"), "#3f322e", "#a87a54", (13, 20), "#4a362e", tip=.3, s=.86),
    "painted-bat": bat(fur("#f08a3c"), "#33282a", "#f7b87a", (14, 32), "#f0a878", bones="#f08a3c", tip=.5, s=.94),
    # ---- the cave
    "olm": (tailed("body", [(20, 236, 7), (70, 244, 15), (130, 232, 17), (196, 240, 18), (262, 238, 18), (312, 226, 16)], fur("#f3cfc4"), line("M20 236 C70 226 120 220 170 226", 4, "#fbe6de")) + line("M118 246 l-8 20 l-9 4 M110 266 l3 9 M288 240 l10 22 l-5 9 M298 262 l12 6", 7, "#e8b8ac")
            + line("M308 214 C300 196 286 190 276 192 M314 210 C312 190 302 178 290 176 M306 228 C294 214 282 212 272 216", 9, "#e0485a") + at(352, 222, -4, shaded("head", "M-40 -10 C-30 -24 -4 -22 30 -12 C52 -6 58 6 46 14 C20 22 -20 22 -40 14Z", *fur("#f6d8ce")) + line("M50 8 C34 10 20 10 6 8", 2.4, "#b8705f") + E(4, -8, 2.5, 2.5, "#c98a7a"))),
    "texas-salamander": (tailed("body", [(26, 220, 4), (80, 232, 17), (140, 236, 17), (210, 230, 21), (270, 226, 19), (304, 222, 14)], fur("#fbeee6"), E(210, 246, 60, 8, "#f3c8c0")) + line("M172 246 l-16 26 l-14 4 M156 272 l0 12 M262 242 l14 26 l-6 12 M276 268 l14 6", 6, "#f0d0c6")
                         + line("M302 210 C292 188 276 178 262 180 M308 206 C304 180 292 166 278 162 M300 226 C286 212 272 208 260 212", 9, "#d8303c") + at(346, 214, 0, shaded("head", "M-40 -16 C-24 -28 6 -22 34 -8 C52 2 52 12 38 18 C10 24 -24 24 -40 14Z", *fur("#fbf3ee")) + line("M44 10 C26 12 12 12 0 8", 2.4, "#c98a80") + E(8, -8, 2, 2, "#8a6a62"))),
    "cave-salamander": lizard(fur("#e8702c"), "#f7d88a", dots(LIZARD, 5, 3.5, INK, .4, 4) + dots(LIZARD, 5, 3, INK, -.1, 6), face=spots([(-14, -8, 3), (4, -12, 2.5), (30, -8, 2.5), (-4, 8, 2.5)], INK), nail=None, iris="#1c1412"),
    "swiftlet": flier("#4a3f3c", "#8a7a70", None, (INK, 6, 8, .4), "#2f2826", "#3a312e", "long", (44, 5, 14)),
    "oilbird": bird("#a0623a", "#c98f5c", beak=("#d9c0a0", 26, 18, .8), legs=("#d9a08c", 18), tail=(96, 18), marks=freckles(STANDING[1:], 7, (.5, 0, -.5), 3.4, "#fbf3e4"), bar=spots([(-90, 6, 4), (-66, 14, 4), (-40, 8, 4), (-22, 18, 4), (-56, -4, 3.5)], "#fbf3e4"), over=line("M30 8 l16 12 M26 12 l12 16", 2.4, "#7a4a2c"), eye="#c8402c"),
    "cave-swallow": flier("#2f4a8a", "#f3e6d4", "#2a3a6a", (INK, 6, 8, .1), "#2a2a34", "#3a3a48", "long", (46, 5, 6), "#3a3a48", hood=D("M-44 4 C-14 8 14 4 40 2 V40 H-44Z", "#e0a06a") + D("M14 -34 H40 V-16 H16Z", "#b85a2c")),
    "cave-racer": snake(fur("#d9c088"), "#f6ecd0", stripe(SNAKE, .1, 8, "#4a3c2c") + stripe(SNAKE, .1, 2.5, "#e6d29a"), fur("#cfc4b4"), line("M40 -4 L-14 8", 6, "#33281e"), s=.95),
    "whip-spider": (line("M252 140 C300 60 380 30 430 60 M252 192 C300 272 380 302 430 272", 4, "#5a4034") + bug_legs([[(230, 166 + k * 30), (230 + a, 166 + k * b), (230 + c, 166 + k * d)] for k in (-1, 1) for a, b, c, d in ((20, 100, 60, 150), (-34, 96, -40, 150), (-84, 78, -130, 122))], 11, fur("#6a4a38"))
                    + "".join(E(230 + a, 166 + k * b, 8, 8, "#e0b88a") for k in (-1, 1) for a, b in ((20, 100), (-34, 96), (-84, 78))) + line("M266 142 L316 112 L340 148 M266 190 L316 220 L340 184", 14, "#4a3026") + line("M322 120 l12 -6 M334 134 l12 -2 M322 212 l12 6 M334 198 l12 2", 5, "#4a3026")
                    + oval("back", 156, 166, 62, 38, fur("#8a6248"), line("M-40 -40 V40 M-20 -40 V40 M0 -40 V40 M20 -40 V40 M40 -40 V40", 4, "#5a3c2c")) + shaded("front", "M212 166 C208 130 240 118 264 130 C284 142 286 190 264 202 C240 214 208 202 212 166Z", *fur("#6a4a38"), spots([(240, 150, 4), (240, 182, 4), (228, 166, 4)], "#c9a078")) + spots([(272, 160, 3.5), (272, 172, 3.5)], INK)),
    "camel-cricket": cricket(fur("#c99a5c"), marks=bars_(range(110, 280, 22), 150, 240, "#8a5c34", 7), humped=22, feel=150, leg_marks=bars_(range(110, 200, 18), 90, 230, "#8a5c34", 6), back_leg=1.4),
    "cave-weta": cricket(fur("#8a5a34"), marks=bars_(range(100, 280, 20), 150, 240, "#c9945c", 5), humped=16, feel=160, back_leg=1.9),
    "cave-spider": spider(fur("#a8683a"), "#7a4630", E(20, -14, 14, 9, "#e6c08a") + E(20, 14, 14, 9, "#e6c08a") + E(-22, 0, 16, 10, "#6a3c26"), fur("#8a4e30"), "#3a2018", 1.0, reach=1.05),
    "fungus-glowworm": (line("M120 90 V230 M168 90 V270 M216 90 V214 M264 90 V286 M312 90 V240", 2.5, "#cfe6ee") + spots([(x, y, 5) for x, end in ((120, 230), (168, 270), (216, 214), (264, 286), (312, 240)) for y in range(116, end + 1, 24)], "#e6fbff") + D(tube((84, 84, 9), (150, 72, 13), (230, 78, 14), (310, 70, 13), (352, 78, 10)), "#a89878")
                        + "".join(E(x, 74, 3, 11, "#8a7a5c") for x in range(110, 340, 24)) + E(84, 82, 34, 28, "#7ff0ff55") + E(84, 82, 22, 18, "#8ff6ff99") + E(84, 82, 13, 11, "#d6ffff") + E(356, 78, 11, 9, "#6a5238") + E(360, 76, 2.5, 2.5, INK)),
    "cave-beetle": (line("M352 158 C380 130 410 130 436 140 M352 174 C380 202 410 202 436 192", 4, "#a85a2c") + bug_legs([[(a, 166 + k * 14), (b, 166 + k * 80), (c, 166 + k * 128)] for k in (-1, 1) for a, b, c in ((290, 330, 372), (240, 232, 226), (190, 140, 96))], 7, fur("#b0662c"))
                    + oval("case", 164, 166, 78, 60, fur("#c9742c"), shine("M-40 -34 Q0 -50 40 -32", 8, .5)) + D(tube((236, 166, 9), (280, 166, 13), (316, 166, 8)), "#b0602a") + oval("head", 338, 166, 22, 13, fur("#b0602a"))),
    "giant-huntsman": spider(fur("#c9a070"), "#b88c5c", line("M-40 0 H40 M-20 -14 L0 0 L-20 14", 4, "#8a6440"), fur("#b88c5c"), "#6a482e", .72, reach=1.16, thin=10, on_front=line("M-22 0 H22", 4, "#8a6440")),
    "dragon-millipede": ("".join(line(f"M{40 + i * 19} {190 + 14 * sin(i * .5):.0f} l{-6 + k * 2} {k * 34} M{40 + i * 19} {190 + 14 * sin(i * .5):.0f} l10 {k * 38}", 4, "#c8385c") for i in range(17) for k in (-1, 1)) + "".join(at(40 + i * 19, 190 + 14 * sin(i * .5), 0, D("M-10 -12 L-14 -30 L2 -17 L12 -28 L10 12 L12 28 L2 17 L-14 30 L-10 12Z", "#f0527c" if i % 2 else "#e03a68")) for i in range(18))
                         + line("M376 200 C396 184 408 180 420 184 M376 208 C396 220 410 224 422 218", 4, "#c8385c") + E(372, 202, 16, 15, "#f0527c") + spots([(380, 196, 3), (380, 208, 3)], INK)),
    "cockroach": beetle(fur("#a8502c"), fur("#d99a4c"), line("M-90 0 C-40 -30 20 -40 90 -30 M-90 0 C-40 30 20 40 90 30", 4, "#7a3420"), line("M350 158 C390 130 410 90 404 50 M350 174 C390 202 410 242 404 282", 4, INK), "#8a4a2c", fur("#7a3a22"), 46),
    "woodrat": beast(fur("#9a8878"), "#f6f1e8", ((84, 230, 8), (44, 244, 7), (0, 232, 6), (-28, 212, 4)), (15, 22, .1), 2, .95, over=whiskers(38, 8, 30, "#fff6e8"), eye="#1a100c", tall=-16, s=1.12),
    "langur": monkey(BLACK, "#3a3230", "long", far(BLACK), over=line("M-24 14 C-10 20 -8 24 0 28 M36 14 C24 20 20 24 12 28", 7, "#ffffff"), hood="", mane_=D("M-10 -34 L6 -76 L24 -34Z", "#2a2624"), eye="#c9803a"),
    "ringtail": beast(fur("#c9a878"), "#f6ead2", ((86, 218, 13), (52, 196, 18), (32, 154, 20), (34, 108, 18), (54, 76, 9)), (13, 24, .3), 4, .8, tail_marks=rings([(86, 218, 14), (52, 196, 19), (32, 154, 21), (34, 108, 19), (54, 76, 10)], 8, 7, "#241c18", 4), over=E(20, -8, 13, 12, "#fbf6ea") + look(20, -8, 7.5, "#3a2416", INK) + whiskers(40, 8, 26, "#ffffff")),
    # ---- the night
    "eagle-owl": owl(fur("#a06c38"), "#c99a5e", "#dcb478", "#f0802a", bars_((196, 210, 224, 238, 252), 160, 212, "#4a2f1c", 7) + chest_dots([(200, 230, 20), (250, 240, 20)], 2.5, "#7a5230"), True),
    "barred-owl": owl(fur("#9a8878"), "#d9cfc2", "#f0e8dc", "#3a2418", bars_((190, 204, 218, 232, 246, 260), 180, 280, "#7a5c44", 6) + line("M178 146 H270 M182 158 H266 M186 170 H262", 5, "#7a5c44"), ring="#5a4636"),
    "little-owl": owl(fur("#8a6a4c"), "#e6dcc8", "#f3ead8", "#f7dc3a", bars_((196, 212, 228, 244), 170, 250, "#8a6440", 8) + spots([(200, 62, 3.5), (224, 56, 3.5), (248, 62, 3.5), (212, 72, 3), (238, 72, 3)], "#ffffff")),
    "long-eared-owl": at(224, 166, 0, at(-224, -166, 0, owl(fur("#a87c4c"), "#e0a868", "#e6c894", "#f58a2c", bars_((194, 210, 224, 238, 254), 160, 262, "#5a3c24", 5), True)), .86, 1),
    "great-grey-owl": owl(fur("#8f8c88"), "#c9c6c0", "#d9d5cd", "#f7d83a", bars_((190, 207, 224, 241, 258), 160, 280, "#6a6662", 7) + D("M204 138 C214 146 222 146 224 142 C226 146 234 146 244 138 L236 150 H212Z", "#ffffff"), ring="#4a4644"),
    "screech-owl": owl(fur("#9a948c"), "#b8b2a8", "#d0cac0", "#f7dc3a", bars_((196, 210, 224, 238, 252), 164, 256, "#4a4540", 4), True),
    "screech-owl-red": owl(fur("#b8683a"), "#d08a58", "#ecd0ac", "#f7dc3a", bars_((196, 210, 224, 238, 252), 164, 256, "#8a4422", 4), True),
    "spectacled-owl": owl(fur("#4a3428"), "#33241c", "#ecc27c", "#f7c42c", D("M160 146 C190 170 258 170 288 146 V176 C258 192 190 192 160 176Z", "#4a3428"), ring="#ffffff"),
    "fish-owl": owl(fur("#a8783e"), "#c9964e", "#dca85a", "#f7d02c", bars_((190, 202, 214, 226, 238, 250, 262), 164, 274, "#5a3a1e", 3.5), True),
    "white-faced-owl": owl(fur("#a09c98"), "#ffffff", "#c9c5c0", "#f58a1c", bars_((196, 210, 224, 238, 252), 160, 258, "#3a3634", 3), True, ring="#2a2422"),
    "bushbaby": monkey(fur("#a89888"), "#c9bcae", "long", fur("#e0c8a0"), tall_ears(fur("#a89888"), 17, 50), over=big_eyes("#d9862c", 14, "#4a3c34"), ears=False, legs_=fur("#c9a878")),
    "aye-aye": monkey(fur("#4a3e38"), "#b0a294", "long", BLACK, tall_ears(BLACK, 21, 46, "#8a7468", 48) + "".join(at(6, 0, a, D("M-10 -34 L2 -58 L10 -34Z", "#6a5c54")) for a in range(-60, 61, 20)), over=big_eyes("#f0a83a", 11, "#5a4a42"), ears=False),
    "slender-loris": monkey(fur("#b8764a"), "#f0dcc4", "none", fur("#d9b090"), over=big_eyes("#a85a24", 16, "#7a4228") + D("M2 -34 H10 L12 8 H0Z", "#fbf0e0")),
    "mouse-lemur": monkey(fur("#a08c78"), "#c9b8a4", "long", fur("#e6cdb4"), tall_ears(fur("#a08c78"), 15, 34, "#e6b8a4"), over=big_eyes("#c9742c", 14, "#7a5c48") + D("M2 -30 H10 L12 8 H0Z", "#fbf3e6"), ears=False, belly="#fbf3e6"),
    "night-monkey": monkey(fur("#8a8074"), "#6a5a4c", "long", far(fur("#6a6054")), hood=D("M-14 -38 L6 -26 L28 -38 L36 -22 L6 -16 L-24 -22Z", "#fbf6ea") + E(-14, -10, 17, 17, "#fbf6ea") + E(26, -10, 17, 17, "#fbf6ea"), over=big_eyes("#b8682c", 13), belly="#e0b078", ears=False, tail_marks=D("M40 120 H90 V200 H40Z", INK)),
    "nightjar": bird("#8a7a68", "#a8947c", beak=(INK, 2, 10, .2), legs=("#8a6a5c", 14), tail=(104, 18), marks=freckles(STANDING, 4, (.6, .2, -.3), 4, "#4a3c30"), bar=bars_(range(-96, -10, 11), -20, 20, "#4a3c30", 4) + spots([(-34, 4, 5), (-52, 12, 5), (-70, 14, 4)], "#e6d6b8"), hood=line("M34 10 C16 16 -6 14 -20 8", 4, "#f3e6cc") + spots([(-14, -18, 3), (2, -22, 3), (-22, -6, 3)], "#4a3c30"), big=1.05),
    "potoo": owl(fur("#b8b0a4"), "#c9c0b4", "#d6cec2", "#4a2c1a", freckles([(200, 170, 26), (224, 216, 40), (248, 170, 26)], 4, (.6, 0, -.6), 4, "#6a6056"), ring="#5a4c42") + line("M186 132 Q224 158 262 132", 5, "#5a4c42"),
    "kakapo": bird("#6fa03c", "#b8c05a", beak=("#c9c0b0", 14, 26, .7), legs=("#a8a098", 26), tail=(66, 18), marks=bars_(range(112, 290, 13), 110, 250, "#3f6424", 4), bar=bars_(range(-100, -6, 12), -20, 24, "#3f6424", 4), hood=E(20, 2, 18, 20, "#c9b878") + line("M8 -4 l-10 -6 M8 6 l-12 2 M12 16 l-9 9", 2.4, "#8a7a44"), big=1.12, low=.9),
    "luna-moth": moth("#b8e08a", "#b0dc84", "#f3f0e0", line("M10 -42 C40 -90 104 -116 166 -98", 8, "#a8506a") + spot(96, -66, (9, "#e6c04a"), (5, "#5a3a4a")), spot(66, 28, (9, "#e6c04a"), (5, "#5a3a4a")), "tailed", 1.0),
    "comet-moth": at(0, -14, 0, moth("#f7d02c", "#f3c82c", "#e8a82c", line("M120 -116 C132 -80 126 -40 100 -8", 5, "#c9502c") + spot(92, -60, (15, "#a83a24"), (9, "#e8a08a"), (5, INK)), spot(66, 24, (13, "#a83a24"), (8, "#e8a08a"), (4, INK)) + D("M40 104 H100 V160 H40Z", "#c9502c"), "tailed", 1.1)),
    "deaths-head": moth("#5a4030", "#f0b83a", "#f0b83a", line("M50 -72 C60 -50 56 -30 44 -12 M120 -92 C126 -66 112 -40 92 -22", 5, "#c9a070") + spots([(84, -52, 5)], "#f3dcae"), line("M20 34 C50 34 80 24 104 6 M20 16 C44 16 70 8 92 -4", 6, "#33241c"), "hawk", 1.7, False, D("M-40 -80 H40 V-14 H-40Z", "#3a2a22") + E(0, -34, 11, 12, "#f3dfb0") + spots([(-4, -35, 3), (4, -35, 3)], INK) + line("M-20 6 H20 M-20 22 H20 M-20 38 H20", 5, "#33241c")),
    "elephant-hawkmoth": moth("#b8a044", "#e8608a", "#c9a850", line("M20 -10 C80 -30 140 -60 196 -84", 9, "#e8608a") + line("M40 -56 C90 -70 140 -80 180 -84", 4, "#e8608a"), D("M0 -30 C40 -24 70 -14 80 -6 L20 6Z", "#3a2a30"), "hawk", 1.5, False, line("M0 -60 V70", 5, "#e8608a") + line("M-14 -44 V20 M14 -44 V20", 4, "#e8608a")),
    "emperor-moth": moth("#a89a94", "#e8943c", "#8a7468", line("M150 -106 C160 -70 146 -34 120 -10 M50 -78 C62 -50 56 -26 46 -6", 6, "#f3e6e0") + spot(98, -62, (17, "#f3dcae"), (12, INK), (5, "#c9605a")), line("M110 10 C104 50 90 74 66 88", 6, "#f7ecd8") + spot(70, 32, (16, "#f3dcae"), (11, INK), (5, "#c9605a")), "moth", 1.1),
    "peppered-moth": moth("#ece8e0", "#ece8e0", "#d9d4ca", freckles([(30, -30, 20), (90, -60, 40), (150, -80, 24)], 3, (.8, .3, -.2, -.7), 3.4, "#33302c"), freckles([(30, 10, 14), (70, 30, 40), (110, 40, 20)], 3, (.7, .1, -.6), 3, "#33302c"), "moth", .9),
    "peppered-moth-dark": moth("#3a3634", "#3f3b38", "#2f2b2a", veins("#55504c"), "", "moth", .9),
    "cecropia": moth("#6a4a3c", "#7a5444", "#c9502c", line("M126 -114 C138 -76 130 -36 104 -6", 9, "#f3e6d4") + line("M136 -114 C148 -76 140 -36 114 -6", 8, "#d8603c") + D("M84 -50 C94 -70 110 -70 112 -62 C104 -54 98 -46 96 -38Z", "#f3dcc4") + spot(166, -92, (7, "#e6d0f0"), (4, INK)), line("M118 6 C116 50 96 76 60 82", 8, "#f3e6d4") + line("M128 8 C126 56 102 86 66 94", 7, "#d8603c") + E(64, 30, 13, 8, "#f3dcc4"), "moth", 1.4, stripes=line("M-24 6 H24 M-24 22 H24 M-24 38 H24", 6, "#fbf3e4")),
    "rosy-maple": moth("#f7d84a", "#fbeeb0", "#f7d23a", D("M0 -60 C40 -70 50 -40 40 0 H0Z", "#f0709a") + D("M124 -130 C136 -80 130 -40 100 0 H200 V-130Z", "#f0709a"), D("M130 0 C126 50 106 80 76 100 H140 V0Z", "#f7a8c0"), "moth", 1.6),
    "io-moth": moth("#f0c23a", "#e8a03a", "#e6a83a", line("M60 -84 C70 -56 66 -30 52 -8 M132 -110 C140 -76 130 -40 108 -14", 4, "#a86a24"), line("M112 12 C110 50 92 74 64 84", 6, "#c8402c") + spot(68, 34, (27, "#f7d86a"), (22, INK), (14, "#3f5a8a"), (5, "#ffffff")), "moth", 1.3),
    "springhare": beast(fur("#c9925a"), "#fbf3e4", ((86, 214, 9), (46, 196, 11), (12, 176, 13), (-14, 160, 9)), (11, 40, .4), -4, .92, tail_marks=D("M-40 130 H16 V210 H-40Z", INK), over=look(20, -8, 8.5, "#2a1810", INK), tall=8),
    "flying-squirrel": beast(fur("#a88a6c"), "#fbf6ea", ((88, 216, 14), (52, 206, 18), (10, 200, 17), (-20, 196, 8)), (10, 15, .1), -6, .84, stripe(STRIPE3, -.35, 9, "#e6cfae") + stripe(STRIPE3, -.2, 5, "#4a3a2e"), over=look(20, -8, 9.5, "#1c100a", INK)),
    "brushtail": beast(fur("#9a948c"), "#f3ecdf", ((88, 218, 14), (54, 206, 20), (26, 170, 22), (22, 128, 12)), (13, 32, .3), 4, 1.0, tail_marks=D("M-10 90 H60 V200 H-10Z", "#2a2624"), over=whiskers(38, 8, 26, "#fff6e8"), nose_="#e0988e", tall=4),
    "civet": beast(fur("#b8b0a4"), None, ((86, 206, 14), (48, 220, 15), (14, 234, 13), (-14, 240, 6)), (13, 15, .1), 8, .96, blot(STRIPE3, 6, 8, INK, None, .35, 4, 1.4) + blot(STRIPE3, 6, 8, INK, None, -.2, 6, 1.4) + line("M80 180 C140 166 220 162 290 160", 9, INK), rings([(86, 206, 15), (48, 220, 16), (14, 234, 14), (-14, 240, 7)], 6, 5, INK, 3), D("M2 -14 H40 L30 18 H-4Z", INK), legs_=BLACK, tall=24),
    "striped-hyena": dog(fur("#c9b89a"), None, None, None, (15, 38), bars_(range(108, 270, 19), 120, 206, "#2f2721", 6) + line("M80 146 C140 130 220 126 300 120", 12, "#3a302a"), 18, "#3a302a", 1.25, inner="#8a746a"),
    "aardwolf": dog(fur("#d9b886"), "#efdcb8", INK, "#3a2c22", (14, 42), bars_(range(112, 270, 24), 124, 200, "#4a3626", 5) + line("M80 148 C140 134 220 130 300 122", 10, "#7a5c3e"), 17, "#3a2c22", 1.05, inner="#b8947c"),
    "kinkajou": beast(fur("#c98a3c"), "#e6b86a", ((86, 218, 12), (44, 230, 12), (6, 212, 11), (-6, 170, 10), (22, 146, 7)), (12, 13, 0), -6, .92, over=look(20, -8, 8, "#3a2010", INK)),
    "polecat": beast(fur("#5a4234"), None, THICK, (10, 13, 0), 2, .78, stripe(STRIPE3, .1, 26, "#a8845c"), face=D("M30 -12 H70 V34 H22Z", "#f3ece0") + line("M-26 -18 L-6 -30", 9, "#f3ece0") + D("M2 -18 H36 V6 H0Z", "#2f231c")),
    "garden-dormouse": beast(fur("#b87a4a"), "#ffffff", ((86, 226, 6), (44, 236, 6), (2, 226, 8), (-26, 208, 13)), (15, 24, .1), 0, .94, tail_marks=D("M-50 180 H14 V270 H-50Z", "#ffffff"), face=D("M44 0 L4 -20 L-30 -12 L-32 6 L4 6Z", INK) + D("M-40 4 L10 6 L44 6 V40 H-40Z", "#ffffff"), tall=-18, s=1.14),
    "fat-dormouse": beast(fur("#a8a29a"), "#ffffff", ((88, 218, 13), (54, 214, 19), (16, 206, 20), (-12, 200, 10)), (12, 15, 0), -4, 1.04, over=E(20, -8, 12, 11, "#4a4440") + look(20, -8, 7, "#1c100a", INK), tall=-22, s=1.12),
    "fishing-cat": cat(fur("#a89878"), "#efe6d2", rings([(74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6)], 6, 3, INK, 6), freckles([(92, 158, 34), (140, 156, 46), (200, 158, 47), (262, 150, 50), (312, 138, 42)], 5, (.65, .35, .05, -.25), 4.6, "#2f281f", 2.0), legs_dotted(r=4), face=line("M-26 -16 L18 -30 M-28 -4 L14 -20", 4, "#2f281f"), tail_joints=((74, 146, 10), (50, 170, 9), (42, 198, 8), (32, 214, 7))),
    "palm-civet": beast(fur("#8a7c6c"), None, ((86, 212, 12), (48, 224, 12), (6, 228, 11), (-28, 222, 7)), (12, 17, .1), 10, .9, blot(STRIPE3, 7, 5, "#33291f", None, .3, 4) + stripe(STRIPE3, .75, 6, "#33291f"), D("M-50 190 H30 V250 H-50Z", "#2f261e"), D("M4 -34 H44 L62 24 H8Z", "#2f261e") + E(32, -16, 7, 5, "#e6dccc") + E(24, 6, 7, 5, "#e6dccc"), legs_=fur("#33291f"), tall=10),
    "glow-worm": ("".join(line(f"M{x} 176 l{dx} {k * 40}", 6, "#4a3828") for x, dx in ((250, -8), (274, 8), (298, 22)) for k in (-1, 1)) + "".join(E(92 + i * 23, 176, 17, 27 - abs(i - 5) * 1.6, "#7a5c3c" if i % 2 else "#93704a") for i in range(3, 10)) + E(110, 176, 52, 40, "#c8ff5a44") + E(110, 176, 38, 30, "#d6ff7a88")
                  + "".join(E(88 + i * 23, 176, 16, 20 + i * 2, "#e6ff8a" if i % 2 else "#c9f74a") for i in range(3)) + oval("collar", 318, 176, 26, 26, fur("#6a4c30")) + E(346, 176, 11, 12, "#3a2a1c") + line("M352 170 l16 -10 M352 182 l16 10", 4, "#3a2a1c")),
    "mole-cricket": cricket(fur("#8a6440"), "#b08a5a", feel=60, back_leg=.35, over=shaded("dig", "M268 214 C290 206 318 226 340 226 L330 236 L346 242 L330 248 L342 260 L322 258 L318 270 C296 268 272 244 268 214Z", *fur("#7a5434")), tail=line("M98 226 L40 210 M98 230 L40 244", 4, "#6a482c")),
    "bush-cricket": cricket(fur("#6fb83c"), "#7cc84a", marks=line("M96 200 C160 180 220 176 280 176", 5, "#a8784a"), feel=170, back_leg=1.6),
    "cockchafer": beetle(fur("#a8622c"), fur("#3a2a24"), line("M-90 -20 H90 M-90 20 H90 M-80 -38 H70 M-80 38 H70", 3, "#7a4420"), "".join(line(f"M350 {166 + k * 12} l14 {k * 14}", 5, "#c9742c") + "".join(line(f"M364 {166 + k * 26} l{22 + i * 3} {k * (4 + i * 8)}", 5, "#e0914a") for i in range(5)) for k in (-1, 1)), "#7a4420", w=58),
    # ---- soaring birds
    "lammergeier": flier("#4a4648", "#e8a05a", "#f0dcc0", ("#8a8a90", 20, 16, .6), "#2f2c30", "#3a363a", tail=(96, 5, -30), hood=D("M44 -14 L4 -16 L6 0 L24 6 L20 40 H34 L40 4Z", INK), over=line("M26 14 l2 18 M20 14 l-1 16", 4, INK), eye="#e8d03a"),
    "wedge-tailed-eagle": flier("#4a3426", None, "#7a5236", ("#d9c8b0", 20, 18, .6), "#241a14", "#5a4030", tail=(92, 7, -34), marks=line("M20 -30 C60 -64 100 -72 140 -60", 7, "#8a6240")),
    "bateleur": flier("#8a8a8e", "#26222a", "#1f1c22", ("#e8842c", 18, 18, .5), "#1c1a1e", "#26222a", tail=(30, 5, 0), tail_c="#a8482c", hood=D("M44 -20 L12 -18 L14 8 L44 14Z", "#d8302c"), chest="", eye="#4a2c18", marks=D("M0 -40 C40 -84 90 -92 150 -72 L146 -58 C90 -74 44 -50 4 -16Z", "#a8683c")),
    "white-backed-vulture": flier("#b09a7c", "#c9b496", "#5a5450", (INK, 18, 18, .5), "#2f2824", "#4a3e36", tail=(40, 5, 0), neck=16, hood="", chest=D("M-30 -70 H30 V-44 H-30Z", "#5a5450") + D("M-30 -46 C-10 -32 10 -32 30 -46 V-28 C10 -18 -10 -18 -30 -28Z", "#fbf6ea")),
    "turkey-vulture": flier("#3f322c", None, "#c8402c", ("#f3e6cc", 14, 13, .5), "#5a4c46", "#6a5c56", tail=(64, 5, -10), cap=.62),
    "king-vulture": flier("#fbf6ea", None, "#5a3a4a", ("#f0802c", 18, 17, .5), "#1f1c20", "#26222a", tail=(38, 5, 0), tail_c="#26222a", hood=D("M-44 -44 H20 V-22 L-44 -4Z", "#d8402c") + D("M-44 14 L10 18 L4 40 H-44Z", "#f0a83a"), chest=D("M-30 -70 H30 V-44 H-30Z", "#f0a83a") + D("M-30 -46 C-10 -32 10 -32 30 -46 V-30 C10 -20 -10 -20 -30 -30Z", "#6a6460"), over=E(34, -10, 7, 6, "#f0902c"), eye="#ffffff"),
    "harpy-eagle": flier("#4a4c54", "#f3f0ea", "#a8aab0", (INK, 18, 18, .6), "#33343c", "#6a6c74", tail=(92, 5, 0), marks=bars_(range(40, 150, 26), -90, 20, "#33343c", 5), chest=D("M-30 -70 H30 V-24 H-30Z", "#3a3c44"), over=D("M-20 -22 L-40 -52 L-6 -34Z M0 -30 L-2 -60 L16 -30Z", "#5a5c64")),
    "red-kite": flier("#a8522c", "#b85a2c", "#cfc8be", ("#e8b83a", 14, 13, .6), "#26201e", "#5a3a2a", tail=(74, 6, 34), tail_c="#c9682c", marks=D("M112 -100 H150 V0 H116Z", "#f3ece0"), eye="#f0d83a"),
    "brahminy-kite": flier("#a8502c", "#fbf8f2", "#fbf8f2", ("#c9c0a8", 14, 15, .6), "#26201e", "#8a4026", tail=(58, 5, -6), tail_c="#b8623a"),
    "frigatebird": flier("#26242c", None, None, ("#b8b0a8", 44, 10, .5), "#1c1a20", "#33303a", "long", (96, 4, 40), chest="", over=E(4, 30, 24, 26, "#e0302c") + E(-4, 22, 7, 8, "#f2705c")),
    "gannet": flier("#fbfaf6", None, "#f3d48a", ("#a8b8c4", 32, 14, .1), "#1f1c20", "#f0ece2", "long", (54, 5, -26), "#fbfaf6", hood="", eye="#a8d0e6", over=line("M36 -6 L10 -8", 3, INK), neck=10),
    "gyrfalcon": flier("#f3f1ec", None, None, ("#8a98a4", 14, 13, .6), "#8a8682", "#e6e2da", "long", (70, 5, -8), "#e6e2da", freckles([(20, -20, 26), (90, -44, 24), (170, -34, 20)], 3, (.6, 0, -.6), 4, "#5a5652", 1.6), freckles([(0, -40, 13), (0, 0, 20), (0, 50, 10)], 4, (.5, -.4), 3, "#5a5652", 1.6)),
    "long-tailed-skua": flier("#8a8480", "#e6dfd2", "#f3e6b8", (INK, 14, 12, .5), "#33302e", "#4a4542", "long", (52, 5, 0), hood=D(CAP, "#26221f"), bar=D("M-5 90 L-3 170 L0 178 L3 170 L5 90Z", "#33302e")),
    "cape-petrel": flier("#2f2b2c", "#fbfaf6", "#2f2b2c", (INK, 10, 11, .4), "#26222a", "#2f2b2c", "long", (44, 5, -4), "#33302e", spots([(60, -46, 13), (92, -40, 10), (130, -42, 14), (152, -30, 8), (40, -20, 9)], "#fbfaf6"), spots([(-8, -20, 4), (8, 0, 4), (-6, 20, 4), (6, 38, 4)], "#2f2b2c")),
    "storm-petrel": flier("#4a3f3c", None, None, (INK, 6, 9, .4), "#2a2422", "#3a312e", "long", (46, 5, 0), chest=D("M-30 36 H30 V56 H-30Z", "#ffffff"), marks=line("M30 -26 C70 -44 100 -46 130 -40", 7, "#8a7a70"), bar=line("M-7 66 V112 M7 66 V112", 4, "#26201e") + E(-7, 114, 7, 5, "#f0c83a") + E(7, 114, 7, 5, "#f0c83a")),
    "light-mantled-albatross": flier("#6a625e", "#c9c4bc", "#4a4442", (INK, 26, 13, .4), "#3a3533", "#5a5350", "long", (60, 5, -26), over=line("M6 -16 C14 -20 22 -14 20 -4", 3.5, "#ffffff")),
    "bee-eater": flier("#a8582c", "#3aa8b8", "#b8622c", (INK, 28, 9, .4), "#2f6a7a", "#4ab88a", "long", (62, 5, -30), "#2f8a7a", D("M30 -80 H76 V10 H30Z", "#f0c23a"), hood=D("M44 -12 L-24 -12 L-22 -2 L44 0Z", INK) + D("M-20 6 C0 8 20 6 40 4 V40 H-30Z", "#f7d83a"), eye="#c8302c"),
    # ---- frogs and toads
    "goliath-frog": frog(fur("#6a7a4a"), "#d9c88a", freckles([(110, 220, 34), (190, 180, 44), (280, 150, 40)], 5, (.6, .1), 4.500, "#46542e"), s=1.0),
    "horned-frog": frog(fur("#6fa83c"), "#f3e6b8", spots([(130, 214, 17), (180, 182, 15), (222, 204, 14), (238, 150, 12), (160, 236, 12), (320, 150, 9)], "#8a3f28"), "#d9a83a", face=line("M364 160 C320 190 250 186 226 160", 4, "#4a2c1c"), over=D("M270 100 L276 62 L304 92Z", "#6fa83c"), plump=1.06),
    "glass-frog": frog(fur("#b8e08a"), "#e6f7d0", spots([(120, 214, 5), (160, 186, 5), (200, 168, 5), (240, 150, 5), (180, 214, 5), (226, 190, 5)], "#f0f08a") + E(286, 226, 14, 11, "#e08a8a99"), "#f0c83a", pads="#e6f0a8", s=.98),
    "tomato-frog": frog(fur("#e0442c"), "#f7d08a", eye=.85, plump=1.08, iris="#c9a03a"),
    "green-tree-frog": frog(fur("#5fb84a"), "#f3f6dc", spots([(150, 190, 4), (212, 160, 4)], "#ffffff"), "#d9b04a", pads="#8fd07a", face=line("M352 164 C330 180 290 184 256 170", 4, "#ffffff") + line("M356 160 C330 174 300 176 266 168", 3, "#33702a")),
    "corroboree-frog": frog(BLACK, "#e8e08a", line("M90 236 C130 190 190 160 240 140 M130 250 C170 206 220 186 280 166 M180 256 C210 226 260 206 300 190 M270 120 L336 140", 13, "#e6e02c"), "#2a1c14", BLACK, warty=line("M94 246 C120 220 150 214 184 224 M110 262 C140 246 160 244 184 246", 10, "#e6e02c")),
    "cane-toad": frog(fur("#a08054"), "#e6d6ae", spots([(110, 222, 8), (140, 196, 9), (176, 172, 9), (212, 158, 8), (166, 212, 7), (212, 190, 8), (240, 170, 7), (250, 140, 8)], "#7a5a36"), "#c9a03a", warty=spots([(110, 236, 6), (140, 224, 6), (164, 240, 6)], "#7a5a36"), plump=1.1, over=E(246, 150, 22, 11, "#b8986a", -20)),
    "fire-bellied-toad": frog(fur("#6a6e58"), "#f0602c", spots([(120, 214, 9), (160, 186, 9), (204, 164, 9), (236, 184, 8), (186, 212, 8)], "#3a3c30") + spots([(210, 258, 9), (250, 246, 8), (290, 230, 7), (170, 266, 7)], "#26262c"), "#c9803a"),
    "flying-frog": frog(fur("#3faa4c"), "#f7e87a", iris="#e6c83a", pads="#f0c83a", over="".join(D(f"M{x - 6} {y} L{x + 34} {y + 12} L{x + 14} {y + 18} L{x - 10} {y + 16}Z", "#f0b82c") for x, y in ((196, 280), (268, 282))), warty=line("M92 262 C130 270 160 266 186 250", 7, "#f0d83a")),
    "bullfrog": frog(fur("#7a8a3c"), "#e6e09a", freckles([(110, 220, 34), (190, 180, 44)], 6, (.5, 0), 5, "#56642a"), "#d9a83a", face=E(262, 146, 17, 17, "#5a6a2c") + E(262, 146, 9, 9, "#93a44e"), plump=1.08),
    # ---- tortoises and turtles
    "leopard-tortoise": turtle(fur("#c9ae78"), "#dcc07c", spots([(112, 180, 7), (132, 140, 8), (128, 200, 7), (160, 110, 8), (186, 130, 8), (206, 94, 7), (200, 190, 8), (176, 196, 7), (230, 128, 8), (222, 186, 8), (262, 118, 8), (288, 160, 8), (270, 196, 7), (290, 194, 6), (150, 166, 6), (252, 160, 6)], "#33261c"), 120),
    "star-tortoise": turtle(fur("#c9a85c"), "#33281e", rays("#f0d06a"), 114, "#4a3a2a"),
    "desert-tortoise": turtle(fur("#8a7a62"), "#a08254", "".join(E(x, y, rx, ry, "#c9ac74") for x, y, rx, ry in ((116, 176, 14, 20), (204, 110, 26, 12), (204, 186, 24, 14), (282, 176, 14, 20))), 96),
    "box-turtle": turtle(fur("#7a6038"), "#4a3420", rays("#f0a83a"), 104, "#5a4028", marks=spots([(330, 190, 4), (344, 176, 4), (12, 4, 4), (26, -2, 3), (0, 6, 3), (104, 246, 4), (256, 246, 4)], "#f0b03a"), eye="#d8402c", s=.98),
    "radiated-tortoise": turtle(fur("#e0c878"), "#26201c", rays("#f7dc7a") + line("M130 130 L150 150 M158 122 L160 146 M250 122 L246 146 M276 136 L258 152 M160 212 L176 186 M244 212 L232 186", 5, "#f7dc7a"), 124, "#3a3026", face=D("M-24 -40 H40 V-16 H-24Z", "#26201c")),
    "painted-turtle": turtle(fur("#3f4a34"), "#3a4430", line("M84 200 C140 210 260 210 314 200", 4, "#e8d04a"), 62, "#d8482c", "#f0c84a", marks=line("M300 210 C326 200 344 186 360 170 M298 200 C320 192 336 180 350 164 M-18 0 C0 -4 20 0 36 10 M96 230 C104 250 100 270 98 284 M250 230 C260 250 256 270 254 284", 4, "#f0d84a")),
    # ---- spiders
    "goliath-birdeater": spider(fur("#7a4e34"), "#8a5c40", "", fur("#8f6244"), hairy=1, thin=17, big=1.02),
    "greenbottle-tarantula": spider(fur("#e8742c"), "#2f5fa8", "", fur("#3fa89a"), hairy=1, thin=15),
    "redback": spider(BLACK, "#33292a", D("M-60 -8 L-10 -12 L10 -4 L40 -10 V10 L10 4 L-10 12 L-60 8Z", "#e0302c"), big=1.1, thin=8, reach=1.05, s=.98),
    "raft-spider": spider(fur("#5a3a28"), "#6a4630", line("M-60 -34 C-20 -40 30 -36 60 -16 M-60 34 C-20 40 30 36 60 16", 8, "#f3dfb0"), fur("#5a3a28"), big=.85, on_front=line("M-40 -22 C-10 -26 20 -22 40 -8 M-40 22 C-10 26 20 22 40 8", 7, "#f3dfb0"), reach=1.08),
    "crab-spider": spider(fur("#f7d83a"), "#f7e27a", line("M-20 -40 C10 -44 30 -34 44 -22 M-20 40 C10 44 30 34 44 22", 7, "#d8503c"), fur("#f3dc6a"), big=1.12, reach=.92),
    "crab-spider-white": spider(fur("#f6f3ec"), "#eef0e4", line("M-20 -40 C10 -44 30 -34 44 -22 M-20 40 C10 44 30 34 44 22", 7, "#e07a8a"), fur("#f0eee2"), big=1.12, reach=.92),
    "zebra-spider": spider(BLACK, "#5a5450", line("M34 -44 L20 44 M4 -48 L-8 48 M-28 -44 L-38 44", 11, "#ffffff"), BLACK, "#ffffff", .92, line("M-16 -30 V30", 9, "#ffffff"), reach=.8, thin=13),
    # ---- butterflies and dragonflies
    "peacock": moth("#c8442c", "#8a4a34", "#4a342c", line("M10 -42 C40 -94 100 -126 154 -112", 9, "#4a342c") + spot(124, -88, (20, "#f3dc8a"), (15, "#2f3a6a"), (9, "#c8442c")) + spots([(140, -56, 4), (128, -40, 4)], "#ffffff"), spot(88, 24, (24, "#cfc4b0"), (18, INK), (11, "#4a7ad8")), "butterfly", .8, False),
    "painted-lady": moth("#f0904a", "#f0985a", "#8a6a4c", D("M108 -140 H180 V-54 C150 -66 124 -76 108 -140Z", "#2a2226") + spots([(138, -92, 8), (122, -106, 6), (148, -74, 5)], "#ffffff") + spots([(70, -52, 12), (98, -30, 10), (44, -30, 8)], "#2a2226"), spots([(110, 34, 6), (100, 54, 6), (84, 68, 6), (60, 72, 5)], "#2a2226") + line("M20 6 C50 20 70 40 74 60", 4, "#8a4a2c"), "butterfly", .8, False),
    "red-admiral": moth("#2f2624", "#3a2e2a", "#2a2220", line("M44 -94 C70 -70 100 -46 128 -26", 14, "#e8502c") + spots([(130, -96, 9), (114, -106, 6), (146, -78, 5)], "#ffffff"), line("M122 34 C112 66 92 82 66 88", 14, "#e8502c") + spots([(108, 60, 3), (94, 74, 3)], INK), "butterfly", .8, False),
    "apollo": moth("#f6f3ec", "#f6f3ec", "#6a625a", spots([(70, -70, 10), (96, -84, 10), (112, -52, 9), (60, -34, 9), (86, -22, 8)], "#33302e") + line("M150 -108 C160 -76 148 -46 130 -26", 9, "#b8b2a8"), spot(96, 20, (14, INK), (11, "#e0382c"), (4, "#ffffff")) + spot(62, 54, (14, INK), (11, "#e0382c"), (4, "#ffffff")), "butterfly", 1.2, False),
    "glasswing": at(224, 172, 0, both(glass(WINGS["long"][1], "M14 -8 C50 0 80 14 100 24 M14 0 C40 20 56 36 66 46", "#e6f6fa", "#7a3f28", .55, 8) + glass(WINGS["long"][0], "M14 -30 C70 -56 120 -66 170 -66 M14 -18 C60 -30 100 -36 130 -36", "#e6f6fa", "#7a3f28", .55, 8) + line("M128 -78 L120 -34", 11, "#ffffff") + line("M6 -62 C14 -84 28 -92 46 -98", 4, INK)) + shaded("body", tube((0, -44, 11), (0, -10, 12), (0, 60, 5)), *fur("#4a362c")) + E(0, -60, 9, 8, INK)),
    "owl-butterfly": moth("#a88458", "#8a6440", "#5a4030", line("M50 -84 C70 -60 70 -30 50 -8 M100 -108 C116 -76 110 -40 90 -12", 5, "#6a4a30") + D("M130 -130 C150 -90 144 -40 116 -10 H180 V-130Z", "#5a4a6a"), freckles([(20, 10, 14), (70, 30, 50), (110, 50, 20)], 3, (.8, .2, -.4, -.8), 3, "#4a3424") + spot(80, 34, (27, "#e6cf8a"), (22, INK), (9, "#d9a83a")) + E(74, 28, 4, 7, "#ffffff"), "butterfly", 1.0, False),
    "zebra-longwing": moth("#26201f", "#26201f", "#26201f", line("M20 -36 C70 -60 110 -70 150 -74 M20 -14 C60 -20 90 -30 116 -44 M150 -44 L172 -66", 9, "#f3e87a"), line("M12 4 C50 4 80 8 106 16", 9, "#f3e87a") + spots([(34, 38, 4), (52, 46, 4), (72, 48, 4), (90, 42, 4)], "#f3e87a"), "long", .7, False),
    "demoiselle": dragonfly("#2f6fd0", "#2f8ab0", "#dff0f7", "#4a6a9a", D("M64 -84 C80 -96 110 -106 126 -98 L108 -44 C90 -36 70 -30 56 -28Z M60 -30 C80 -34 104 -34 114 -26 L104 10 C80 10 60 4 50 -2Z", "#24408acc"), "#2f5a9a", True),
    "scarlet-skimmer": dragonfly("#e0302c", "#d8402c", "#fff3e6", "#c98a7a", D("M12 -24 C30 -26 44 -22 50 -10 L40 8 L14 -8Z", "#e8a03a99"), "#b8241c"),
    "globe-skimmer": dragonfly("#f0a83a", "#d9a03c", "#fffbe6", "#b89a5a", eyes="#a8502c", marks=line("M0 40 V150", 4, "#7a4a24")),
    # ---- more for thin places
    "cockatiel": bird("#a9a9ae", None, "#f7e26a", beak=("#8a8a90", 12, 20, .6), legs=("#8a8a90", 24), tail=(120, 10), wing="#9a9aa0", tips="#7a7a82", bar=E(-46, -14, 40, 11, "#ffffff"), hood=E(6, 10, 11, 10, "#f0803a"), crest_=line("M-6 -26 C-12 -50 -26 -62 -40 -66 M0 -28 C-4 -54 -14 -68 -24 -76 M6 -28 C6 -50 0 -64 -6 -72", 6, "#f3d84a")),
    "black-cockatoo": bird("#26242a", None, beak=("#5a5a60", 18, 32, .6), legs=("#5a5450", 22), tail=(104, 16), tail_c="#d8342c", wing="#33313a", crest_=D("M-30 -8 C-46 -40 -20 -66 16 -56 C32 -50 36 -36 30 -20Z", "#33313a"), big=1.12),
    "gouldian-finch": bird("#5fb83c", "#f7d83a", "#d8302c", beak=("#f3e6d0", 8, 20, .1), legs=("#e0a08c", 26), tail=(84, 9), tail_c="#26242a", marks=D("M226 220 C240 186 260 154 270 120 L330 116 V196Z", "#8a4ab8"), hood=D("M-44 -44 C-20 -40 -24 0 -12 34 H-44Z", "#4ab8d0") + line("M-20 -34 C-26 -8 -20 14 -10 30", 6, INK), low=1.0),
    "zebra-finch": bird("#a8a4a0", "#fbf6ea", beak=("#e8502c", 8, 21, .1), legs=("#f0903a", 24), tail=(58, 12), tail_c="#26242a", hood=E(-4, 10, 14, 13, "#e8903a") + line("M22 -8 L16 22", 5, INK) + line("M28 -8 L24 20", 4, "#ffffff"), marks=bars_(range(256, 300, 10), 118, 178, "#5a5652", 3) + spots([(160, 214, 5), (180, 220, 5), (200, 222, 5), (146, 208, 4)], "#fbf3e4") + E(176, 222, 0, 0, "#c9682c"), low=1.05),
    "brolga": bird("#a9b0b8", None, "#9aa39a", beak=("#8a8a78", 40, 12, 0), legs=("#4a4648", 108), neck=90, tail=(44, 20), tips="#5a5c64", hood=D("M-44 -6 L-4 -8 L6 8 L-6 40 H-44Z", "#d8402c"), eye="#f0a83a"),
    "king-eider": bird("#26242a", None, "#8fb0d8", beak=("#e0382c", 20, 16, .2), legs=("#d9a04a", 0), wing="#2f2c33", marks=D("M232 210 C244 170 256 130 266 100 L330 90 V190Z", "#f7dcc8") + E(128, 210, 13, 9, "#ffffff"), hood=D("M-20 10 C0 4 20 6 40 8 V40 H-30Z", "#a8d8b0"), over=D("M22 -26 C40 -44 56 -24 50 -2 L26 0Z", "#f0902c") + line("M22 -26 C40 -44 56 -24 50 -2", 3.5, INK)),
    "ethiopian-wolf": dog(fur("#cf6a34"), "#fbf6ea", INK, None, (14, 38), bushy=13, muzzle="#fbf6ea", long=1.25, over=""),
    "vicuna": hoofed(fur("#d9a05c"), "#fbf3e4", head=(332, 44, 6, .78), neck=[(268, 138, 32), (300, 92, 18), (316, 50, 15)], marks="", over="", tail=E(58, 150, 14, 20, "#d9a05c"), ears=(7, 30), muzzle="#f3e0c0", knees=D("M250 130 C270 150 300 160 320 150 L320 200 H250Z", "#fbf6ea")),
    "tahr": hoofed(fur("#7a5a40"), None, curved("i1", [(-4, -24, 10), (-16, -46, 8), (-36, -52, 5), (-50, -42, 1.5)], ("#8a7a68", "#5a4c40", "#3a302a")), heavy=True, mane="".join(D(f"M{250 + i * 12} {112 - i * 7} L{232 + i * 14} {206 - i * 6} L{274 + i * 12} {116 - i * 7}Z", "#a8845c" if i % 2 else "#94714e") for i in range(8)), tail="", face=D("M20 -30 H80 V40 H26Z", "#4a3628")),
    "bandicoot": beast(fur("#b89a74"), "#f6ecd8", ((86, 230, 5), (52, 238, 4), (22, 234, 2.5)), (11, 34, .5), 30, .96, bars_(range(112, 176, 18), 150, 226, "#f3e2c0", 7), nose_="#e0988e", tall=-14, s=1.08),
    "shingleback": lizard(fur("#7a5a3c"), "#e6cf9a", dots([(x, y, r * 1.2) for x, y, r in LIZARD], 4, 7, "#5a3f28", .5, 1) + dots([(x, y, r * 1.2) for x, y, r in LIZARD], 4, 7, "#a8845c", 0, 3) + dots([(x, y, r * 1.2) for x, y, r in LIZARD], 4, 6, "#5a3f28", -.5, 1), over=line("M58 10 C70 14 78 12 84 16", 6, "#3f6ab8"), fat=1.2),
}
DRAWN |= NIGHT

STONE_ = "#9a8a86"
SCENERY |= {
    "stalagmite": bole("M96 306 C110 280 122 230 130 190 C134 174 142 174 146 190 C152 214 160 236 170 246 C184 190 200 100 214 44 C218 30 228 30 232 44 C246 110 262 200 276 240 C286 226 296 200 302 178 C306 166 314 166 318 178 C328 226 340 280 354 306Z", STONE_, line("M206 110 C216 118 232 118 240 110 M194 170 C210 182 240 182 256 170 M182 230 C206 246 250 246 270 232 M126 226 C134 232 144 232 152 226 M298 214 C304 220 314 220 322 214", 5, "#7a6a68")),
    "stone-column": bole("M130 306 C160 280 186 240 190 190 C192 160 190 130 180 90 C172 60 150 30 128 14 H320 C298 30 276 60 268 90 C258 130 256 160 258 190 C262 240 288 280 318 306Z", "#a8968c", line("M196 60 C206 120 206 190 192 250 M224 40 C228 120 228 200 224 270 M252 60 C242 120 242 190 256 250", 6, "#86746c")),
    "crystals": "".join(at(224, 300, r, D(f"M{-w} 6 L{-w} {-h + w} L0 {-h} L{w} {-h + w} L{w} 6Z", c) + D(f"M0 6 L0 {-h} L{w} {-h + w} L{w} 6Z", "#4a2c7a44") + D(f"M{-w} 6 L{-w} {-h + w} L{-w * .4:.0f} {-h + w * .6:.0f} L{-w * .4:.0f} 6Z", "#ffffff66")) for r, h, w, c in ((-58, 130, 17, "#9a6ad0"), (56, 140, 18, "#9a6ad0"), (-32, 190, 22, "#b088e0"), (34, 200, 22, "#a878dc"), (-2, 256, 27, "#c4a0ec"), (-76, 80, 13, "#b088e0"), (74, 84, 13, "#b088e0"))),
    "glow-mushrooms": "".join(line(f"M{x} 304 C{x + 4} {304 - h * .4:.0f} {x - 4} {304 - h * .7:.0f} {x} {304 - h}", 11, "#d6f7c4") + E(x, 304 - h, w * 1.5, w * 1.2, "#9dff8a33") + D(f"M{x - w} {306 - h} C{x - w} {306 - h - w * 1.3:.0f} {x + w} {306 - h - w * 1.3:.0f} {x + w} {306 - h} C{x + w * .4:.0f} {314 - h} {x - w * .4:.0f} {314 - h} {x - w} {306 - h}Z", "#a6f58a") + E(x - w * .3, 296 - h - w * .3, w * .3, w * .16, "#eaffd6") for x, h, w in ((150, 90, 34), (224, 170, 52), (300, 116, 40), (110, 44, 20), (348, 54, 24))),
    "moonflower": stalk([(224, 304), (206, 230), (232, 160), (216, 70)], 7, "#4f8a4a") + "".join(at(x, y, r, D("M0 0 C-30 -8 -44 -40 -26 -58 C-10 -50 -4 -44 0 -36 C4 -44 10 -50 26 -58 C44 -40 30 -8 0 0Z", c)) for x, y, r, c in ((206, 246, -70, "#4f8a4a"), (220, 200, 76, "#5f9c55"), (228, 160, -80, "#4f8a4a"), (220, 104, 84, "#5f9c55")))
                  + "".join(at(x, y, 0, "".join(at(0, 0, a, D("M0 0 C-24 -14 -26 -44 0 -50 C26 -44 24 -14 0 0Z", "#ffffff" if a % 144 else "#eef0ff")) for a in range(0, 360, 72)) + line("M0 0 V-34 M0 0 L32 -10 M0 0 L20 27 M0 0 L-20 27 M0 0 L-32 -10", 3, "#cfd8f0") + E(0, 0, 7, 7, "#f7f0a0")) for x, y in ((160, 168), (286, 132), (214, 58))),
}
