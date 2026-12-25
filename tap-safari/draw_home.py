"""Animals that live with people, on farms, in houses and in the city, and the scenery of the farm and the city. One tool per body type, as in draw.py.
Breeds are forms of one species, like the colour forms of wild animals."""
from draw_night import *  # noqa: F403 -- first, it puts the card tools on the path
from draw_night import BLACK, CAP, D, DRAWN, E, INK, LIZARD, RAT, SCENERY, STRIPE3, WHITE, bars_, beast, bird, bole, bug_legs, cat, crown, curved, dog, dots, flier, freckles, glass, hoofed, lizard, moth, oval, shag, spider  # noqa: F401
from draw import camel

HORN = ("#d9ccb4", "#b0a088", "#7d6e5a")
PINK = "#eda79f"


def cow(coat, patches="", muzzle=PINK, horns=1.0, udder=True, legs_=None, face="", hump="", **more):
    """A cow; `patches` lie on the body, `horns` is their length."""
    horn = lambda n, k: curved(n, [(k * 3, -26, 8), (k * 3 + k * 20 * horns, -34 - 6 * horns, 6), (k * 3 + k * 26 * horns, -34 - 28 * horns, 2)], HORN) if horns else ""  # noqa: E731
    return hoofed(coat, None, horn("i1", -1), horn("i2", 1), patches, legs_, face, heavy=True, head=(350, 104, 14, 1), ears=(11, 28), muzzle=muzzle,
                  under=hump + (E(150, 206, 30, 20, PINK) + "".join(E(x, 226, 4, 8, "#d98a84") for x in (138, 152, 166))) if udder else "", **more)


HOLSTEIN = D("M40 110 C90 86 142 96 138 142 C132 190 84 184 40 196Z", INK) + D("M182 80 C250 74 280 110 254 146 C230 172 184 160 176 130Z", INK) + D("M196 220 C200 184 250 184 262 220Z", INK)


def buffalo_():
    sweep = lambda n, k, c: curved(n, [(-4 * k, -24, 13), (-46 * k, -44, 12), (-88 * k, -36, 9), (-112 * k, -8, 5), (-114 * k, 8, 1.5)], c, "#4a4440")  # noqa: E731
    return hoofed(fur("#6f6a6c"), None, sweep("i1", 1, ("#8a8078", "#665e58", "#453f3b")), "", heavy=True, head=(350, 116, 16, 1.02), ears=(10, 32), muzzle="#4f4a4c", marks=line("M140 108 C132 130 134 160 144 190 M262 96 q14 40 2 76", 3, "#565153"), knees=D("M296 156 Q312 166 336 134 L346 150 Q314 186 290 170Z", "#a39c9c"), legs_=fur("#7d7779"))


def horse(coat, hair, marks="", socks="", blaze=""):
    """A horse with a long mane and tail."""
    sock = "".join(D(f"M{x} 252 h60 v30 h-60Z", socks) for x in (70, 214)) if socks else ""
    fall = D("M326 26 C304 30 290 50 276 70 C258 92 238 98 228 116 C242 122 246 142 262 152 C266 134 288 130 288 110 C304 106 306 88 314 80 C322 64 334 44 326 26Z", hair) + line("M308 46 C300 62 296 76 290 92 M284 74 C276 90 266 100 262 118", 3, mix(hair, "#ffffff", .22))
    return hoofed(fur(coat), None, marks=marks, mane=fall, leg_marks=sock, ears=(8, 24), muzzle=mix(coat, INK, .35), face=D("M14 -34 L30 -22 C44 -12 56 -4 60 6 L48 4 C34 -4 18 -12 6 -18Z", blaze) if blaze else "",
                  over=D("M-16 -28 C2 -38 16 -26 18 -8 C6 -8 -10 -14 -16 -28Z", hair), tail=D("M66 126 C34 134 24 190 30 254 C36 262 46 258 50 246 C66 220 72 176 76 146Z", hair) + line("M56 146 C42 176 40 210 42 240", 3, mix(hair, "#ffffff", .22)))


def wool(c, x, y, rx, ry, n=15, r=25):
    """Curly fleece around (x, y)."""
    spot = [(x + rx * cos(2 * pi * i / n), y + ry * sin(2 * pi * i / n)) for i in range(n)]
    return "".join(E(round(a, 1), round(b + 4, 1), r, r, c[2]) for a, b in spot) + "".join(E(round(a, 1), round(b, 1), r, r, c[1] if b > y else c[0]) for a, b in spot) + E(x, y, rx + 4, ry + 4, c[0]) + "".join(line(f"M{x + dx} {y + dy} q9 -14 18 0 q-2 10 -10 7", 3.5, c[2]) for dx, dy in (((-80, -8), (-46, 20), (-30, -26), (4, 6), (30, -28), (46, 22), (68, -4)) if rx > 60 else ()))


def sheep(fleece, skin, horns=False):
    """Fleece over a small hoofed body, behind the head."""
    c = fur(fleece)
    return hoofed(fur(skin), None, curved("i1", [(-2, -26, 11), (-32, -30, 11), (-42, 0, 8), (-22, 18, 5), (-6, 10, 2)], HORN) if horns else "", at(-334, -104, 0, wool(c, 176, 142, 112, 44) + wool(c, 292, 116, 16, 18, 8, 18)), head=(334, 104, 0, 1), neck=[(270, 146, 30), (300, 122, 22), (322, 108, 16)],
                  ears=(9, 28), tail="", over=wool(c, -12, -28, 14, 7, 7, 10) if not horns else "")


def goat(coat, horns=HORN, marks="", face="", beard="#fbf6ea"):
    return hoofed(fur(coat), None, curved("i1", [(-2, -24, 8), (-10, -50, 7), (-30, -68, 5), (-52, -70, 2)], horns), curved("i2", [(10, -24, 7), (6, -52, 6), (-10, -72, 4), (-30, -78, 2)], horns), marks, face=face, ears=(9, 30), tail=D("M70 142 C48 136 40 112 50 96 C64 104 76 120 80 136Z", coat), head=(330, 72, 10, .94),
                  neck=[(264, 138, 32), (296, 104, 22), (316, 78, 17)], over=D("M20 24 C22 44 28 56 36 62 C42 50 46 36 44 22Z", beard))


def pig(coat, marks="", ears=None):
    """A round pig with a flat nose and a curly tail."""
    ear_ = far(ears or coat)
    body = [(82, 178, 36), (132, 166, 56), (200, 162, 60), (262, 164, 56), (306, 164, 44)]
    return (line("M50 166 C28 156 22 180 36 182 C52 184 44 154 20 158", 8, coat[2]) + hoof("hf", [(124, 200), (142, 236), (134, 262), (138, 286)], 24, far(coat)) + hoof("af", [(282, 200), (300, 236), (296, 262), (298, 286)], 22, far(coat))
            + trunk("body", body, coat, None, marks) + hoof("h", [(102, 200), (118, 236), (102, 262), (108, 288)], 34, coat) + hoof("a", [(256, 200), (262, 236), (258, 262), (260, 288)], 30, coat)
            + at(344, 156, 8, D("M8 -34 C16 -58 38 -62 48 -52 C46 -36 34 -24 22 -20Z", ear_[1]) + shaded("head", "M-44 0 C-46 -34 -18 -46 8 -40 C30 -34 38 -18 56 -14 C66 -10 66 22 56 26 C38 34 20 42 -8 38 C-32 34 -44 20 -44 0Z", *coat)
                 + D("M-26 -30 C-22 -60 4 -66 20 -54 C20 -32 8 -14 -4 -8 C-16 -12 -24 -20 -26 -30Z", ear_[0]) + look(24, -10, 5, "#3a2418", INK) + E(61, 6, 10, 20, mix(coat[0], "#c8505a", .35)) + E(62, 0, 3, 4, "#8a4048") + E(62, 13, 3, 4, "#8a4048") + line("M48 28 C38 30 30 26 26 20", 2.4, coat[2] if coat[0] > "#5" else INK)))


def llama(coat, marks="", fluffy=False, face=""):
    """Llama, or with `fluffy` the rounder alpaca."""
    c = fur(coat)
    fleece = wool(c, 172, 144, 106, 38, 15, 24) + "".join(wool(c, x, y, 13, 14, 8, r) for x, y, r in ((282, 118, 24), (302, 84, 20), (316, 52, 17)))
    k = .74 if fluffy else .82
    return hoofed(c, None, back_horns=at(-330 / k, -20 / k, 0, at(0, 0, 0, fleece, 1 / k)) if fluffy else "", marks=marks, neck=[(266, 138, 34), (298, 98, 24), (310, 50, 20), (318, 28, 17)], head=(330, 20, 0, k), ears=(8, 34), face=face, muzzle=mix(coat, "#ffffff", .5), tail=E(60, 142, 18, 22, c[1]),
                  over=wool(c, -8, -30, 16, 8, 7, 13) if fluffy else "", under="" if fluffy else shag(86, 280, 168, 26, (c[1], c[2]), 12))


def hound(coat, belly, ear_="#8a5a30", flop=True, **more):
    """A pet dog: the wild dog's body with hanging ears."""
    lobe = lambda c, x: at(x, 0, 0, D("M-26 -24 C-10 -36 6 -24 4 -4 C4 16 -6 34 -18 32 C-34 28 -38 -4 -26 -24Z", c))  # noqa: E731
    return dog(coat, belly, **({"ears": (.1, .1)} if flop else {}), **more) + (at(318, 122, 6, lobe(ear_, 0)) if flop else "")


def tabby(coat, pale, stripes=None, marks="", face="", inner="#eab0a4", iris="#7fb04a"):
    """A pet cat with pointed ears and its tail in the air."""
    tail_ = ((74, 146, 9), (44, 124, 9), (34, 82, 8), (46, 44, 6))
    body = [(92, 158, 34), (140, 156, 46), (200, 158, 47), (262, 150, 50), (312, 138, 42)]
    lines_ = bars_(range(116, 300, 26), 102, 150, stripes, 7) if stripes else ""
    return cat(coat, pale, rings(tail_, 5, 3, stripes, 9) if stripes else "", lines_ + marks, ("", "", bars_((100, 118), 200, 226, stripes, 5), bars_((270, 284), 200, 226, stripes, 5)) if stripes else ("",) * 4, before=ear("e4", 366, 66, 14, 14, 34, far(coat), inner, .3),
               over=ear("e3", -24, -28, -18, 17, 36, coat, inner, .3), face=(line("M-4 -44 L0 -26 M8 -46 L10 -28 M20 -42 L18 -26", 4, stripes) if stripes else "") + face, iris=iris, tail_joints=tail_)


COMB, WATTLE = D("M-10 -26 L-14 -52 L0 -40 L6 -60 L16 -42 L28 -52 L30 -22Z", "#d8302c"), D("M22 16 C34 18 32 40 22 44 C12 40 14 22 22 16Z", "#d8302c") + D("M4 -14 H28 V4 H8Z", "#e0584a") + look(12, -8, 5.8, "#e8902c", INK)
CHICK = E(0, 0, 21, 17, "#f7d648") + E(14, -17, 13, 12, "#fbe060") + D("M24 -20 L36 -15 L24 -11Z", "#e8903a") + E(18, -19, 2.6, 2.8, INK) + E(-6, 0, 10, 8, "#e6bd34") + line("M-4 15 V28 M6 15 V28", 3, "#e8903a")


def rooster(back, head, wing, chest, plumes):
    return bird(back, None, head, beak=("#e0b24a", 18, 13, .3), legs=("#e0a840", 44), tail=(0, 1), wing=wing, marks=D("M200 240 C240 220 262 196 268 176 L320 190 V260 H200Z", chest), crest_=COMB, over=WATTLE, behind="".join(line(f"M150 206 C{116 - k * 4} {120 - k * 12} {60 - k * 6} {110 - k * 8} {34 - k * 8 + k * k} {196 - k * 14}", 15, c) for k, c in enumerate(plumes)))


def hen(back, marks="", chicks=True):
    young = at(70, 238, 0, CHICK) + at(330, 238, 0, CHICK) if chicks else ""
    return bird(back, None, beak=("#e0b24a", 18, 13, .3), legs=("#e0a840", 44), tail=(48, 22), marks=marks, crest_=at(0, -8, 0, COMB, .6), over=at(4, 2, 0, WATTLE, .8)) + young


def buzzer(back, front, marks="", head=INK, wing=(74, 24), fuzzy=""):
    """A bee or fly from above, flying right."""
    feet = [[(236, 166 + k * 24), (230 + a, 166 + k * 62), (222 + a * 1.6, 166 + k * 84)] for k in (-1, 1) for a in (-34, 4, 42)]
    wings = "".join(at(238, 166 + k * 20, k * a, glass(f"M0 0 C-20 {-k * -26} {-wing[0]} {k * wing[1] * 1.3:.0f} {-wing[0] * 1.5:.0f} {k * 6} C{-wing[0]} {-k * wing[1] * .5:.0f} -20 {-k * 8} 0 0Z", f"M-8 {k * 4} L{-wing[0]} {k * 12}", "#eaf4fa")) for k in (-1, 1) for a in (-30, -62))
    return bug_legs(feet, 7, BLACK) + line("M306 158 C322 150 330 142 334 130 M306 174 C322 182 330 190 334 202", 4, INK) + oval("back", 176, 166, 58, 34, fur(back), marks) + oval("front", 252, 166, 36, 32, fur(front), fuzzy) + oval("head", 298, 166, 18, 24, fur(head)) + E(304, 150, 9, 11, "#6a3428") + E(304, 182, 9, 11, "#6a3428") + wings


PUTER = line("M250 142 C262 156 284 160 302 150", 7, INK)
HOME = {
    # ---- the farm
    "cow-pied": cow(WHITE, HOLSTEIN, horns=.6, face=D("M-40 -40 H10 C6 -16 -2 10 -10 32 H-40Z", INK)),
    "cow-brown": cow(fur("#b06a3c"), horns=.8, face=D("M10 -34 L30 -22 C46 -12 58 -4 64 4 L44 6 C30 -4 14 -10 0 -16Z", "#fbf6ea")),
    "cow-cream": cow(fur("#e0bd8c"), horns=.8, face="", patches=D("M60 200 C140 180 240 190 320 180 V230 H60Z", "#f3e3c8")),
    "zebu": cow(fur("#d9d4cc"), horns=1.5, muzzle="#5a5452", hump=D("M196 112 C204 66 226 44 252 50 C280 56 290 88 298 116Z", "#aaa49c") + D("M202 112 C210 72 230 52 250 56 C272 62 278 90 284 116Z", "#c9c4bc"), knees=D("M274 150 C296 220 320 196 346 142 L352 190 C330 220 290 230 268 190Z", "#c2bcb4")),
    "bali-cattle": cow(fur("#b8622f"), D("M30 110 C70 130 76 180 60 220 H30Z", "#fbf6ea") + line("M70 112 C140 90 220 88 300 100", 5, INK), "#3a2a24", .7, legs_=WHITE),
    "water-buffalo": buffalo_(),
    "yak-pied": hoofed(WHITE, None, curved("i1", [(-4, -26, 9), (-30, -40, 8), (-34, -70, 5), (-20, -88, 1.5)], HORN), curved("i2", [(8, -26, 8), (30, -40, 7), (34, -66, 4), (24, -82, 1.5)], HORN), heavy=True, head=(348, 130, 16, 1), under=shag(70, 300, 184, 58, ("#efe6d6", "#d9cfc0"), 15), marks=D("M60 90 C120 70 210 80 230 120 C200 170 110 180 60 170Z", "#4a3a30"), face=D("M-40 -40 H20 C10 -10 10 10 4 32 H-40Z", "#4a3a30"), muzzle=PINK, tail=D("M56 130 C26 150 22 214 34 262 C58 244 60 180 68 146Z", "#efe6d6")),
    "horse-bay": horse("#9a5a30", "#2a1d18", socks="#fbf6ea", blaze="#fbf6ea"), "horse-grey": horse("#e4e2de", "#b8b4b0"), "horse-black": horse("#3a3230", "#1a1614", blaze="#fbf6ea"),
    "horse-gold": horse("#d9a052", "#fbf0d4", socks="#fbf6ea"), "horse-pinto": horse("#fbf6ea", "#3a2a22", D("M50 100 C110 86 140 120 120 170 C90 190 60 180 50 170Z", "#a8623a") + D("M190 90 C250 90 290 130 260 170 C220 180 180 140 190 90Z", "#a8623a")),
    "donkey": hoofed(fur("#8f8680"), "#efe9de", mane=upmane("#3a3430"), ears=(10, 46), muzzle="#f2ede4", marks=line("M236 104 C232 130 236 150 240 176", 9, "#4a4440") + line("M70 122 C140 104 220 104 290 112", 6, "#4a4440"), over=E(10, -9, 13, 12, "#efe9de") + look(10, -9, 4.8, "#2a1810", INK)),
    "sheep-white": sheep("#fbf6ea", "#3a3230"), "sheep-cream": sheep("#f0e4cc", "#d9b894", True), "sheep-brown": sheep("#6a4e3c", "#3a2a24"),
    "goat-white": goat("#f3efe6"), "goat-brown": goat("#a8683c", marks=line("M70 122 C140 104 220 104 290 112", 9, "#33241c"), face=line("M-24 -2 L52 8", 7, "#33241c"), beard="#33241c"), "goat-pied": goat("#fbf6ea", marks=D("M190 80 H330 V200 H200 C176 160 176 120 190 80Z", "#4a3228"), face=D("M-40 -40 H80 V40 H-40Z", "#7a4a30")),
    "pig-pink": pig(fur("#f3b5ac")), "pig-spotted": pig(fur("#f0c4b4"), "".join(E(x, y, a, b, "#3a302e", r) for x, y, a, b, r in ((110, 150, 22, 16, 20), (176, 126, 26, 15, -10), (214, 186, 20, 14, 30), (268, 140, 20, 18, 0), (150, 196, 14, 10, 0)))), "pig-black": pig(fur("#4a4244")),
    "alpaca-white": llama("#f6eee0", fluffy=True), "alpaca-brown": llama("#a8704a", fluffy=True),
    "llama": llama("#f3ead8", D("M50 90 H190 C200 130 170 170 130 190 H50Z", "#8a5636")), "llama-brown": llama("#8f5f40"),
    "bactrian": camel("#b8834e", "#7d5230", 2),
    "guinea-pig-pied": beast(WHITE, None, None, (13, 11, .4), -12, 1.04, D("M90 150 C130 150 150 180 130 240 H80Z", "#c9813e") + D("M190 150 H270 C262 190 240 220 200 240 C176 210 180 180 190 150Z", "#3a2c26"), face=D("M-40 -40 H20 C6 -10 0 10 -6 30 H-40Z", "#c9813e") , tall=-32, s=1.4),
    "guinea-pig-gold": beast(fur("#c98a48"), None, None, (13, 11, .4), -12, 1.04, tall=-32, s=1.4),
    "golden-hamster": beast(fur("#dc9c50"), "#fdf6ea", None, (12, 14, 0), -10, 1.02, face=E(12, 18, 28, 13, "#fdf6ea") + line("M-20 6 q4 12 16 14", 5, "#7a5230"), tall=-36, s=1.42),
    "grey-hamster": beast(fur("#a8a4a4"), "#fdf6ea", None, (12, 14, 0), -10, 1.02, face=E(12, 18, 28, 13, "#fdf6ea"), tall=-36, s=1.42),
    "gerbil": beast(fur("#c9a06a"), "#fbf6ea", ((84, 228, 7), (44, 240, 6), (0, 230, 6), (-32, 210, 9)), (10, 14, .1), 0, .94, tail_marks=D("M-60 180 H-6 V250 H-60Z", "#4a3a2c"), eye="#1a100c", tall=-14, s=1.12),
    "dog-golden": hound(fur("#e0ab5c"), "#f3d49c", "#c08440", bushy=17), "dog-dalmatian": hound(WHITE, None, INK, marks=freckles([(104, 178, 25), (148, 172, 35), (204, 172, 36), (256, 164, 36), (290, 150, 27)], 3, (.7, .3, -.1, -.5), 5, INK), bushy=7, muzzle="#ffffff", over=spots([(-20, 4, 4), (0, -18, 4), (10, 8, 3), (34, -8, 3)], INK)),
    "dog-husky": hound(fur("#6a7078"), "#fbfaf6", flop=False, socks="#fbfaf6", bushy=19, muzzle="#fbfaf6", ears=(14, 30), iris="#6ab4e8", tip="#fbfaf6"), "dog-black": hound(fur("#3a3432"), "#a8683a", "#241e1c", bushy=8, socks="#a8683a", muzzle="#a8683a"),
    "cat-orange": tabby(fur("#e89a4a"), "#fdf0dc", "#c06a28"), "cat-grey": tabby(fur("#9a9a9c"), "#f0eeea", "#5a5a60", iris="#e0b03a"), "cat-black": tabby(fur("#3a3638"), "#4a4648", iris="#f0c83a", inner="#8a6a68"),
    "cat-calico": tabby(WHITE, "#ffffff", marks=D("M60 100 C120 96 140 130 120 170 H60Z", "#e8953f") + D("M190 90 H270 C270 130 240 150 200 146 C180 130 180 110 190 90Z", "#33292a"), face=D("M-50 -50 H4 C0 -20 -14 0 -50 6Z", "#33292a") + D("M10 -50 H50 V-20 C30 -24 16 -30 10 -50Z", "#e8953f")),
    "pet-ferret": beast(fur("#c9a878"), "#efe0c0", ((86, 226, 9), (48, 232, 10), (12, 226, 7)), (11, 13, .1), 2, .72, tail_marks=D("M-10 200 H80 V260 H-10Z", "#4a382c"), face=E(20, -8, 24, 11, "#5a4434") + E(48, 10, 14, 12, "#fbf6ea"), legs_=fur("#4a382c"), over=look(20, -8, 5.8, "#1a100c", "#8a7460")),
    "white-ferret": beast(fur("#f6efdc"), None, ((86, 226, 9), (48, 232, 10), (12, 226, 7)), (11, 13, .1), 2, .72, eye="#c8404a", nose_="#e89a94"),
    "hen-white": hen(WHITE), "hen-brown": hen("#b8703c"), "rooster": rooster("#d9732f", "#f0a840", "#8a3a24", "#2a3a34", ("#1f4a40", "#2f7a62", "#1f4a40", "#3a8f74")),
    "rooster-black": bird("#33303a", None, beak=("#26242a", 18, 13, .3), legs=("#33303a", 44), tail=(0, 1), crest_=COMB.replace("#d8302c", "#4a4450"), over=(D("M22 16 C34 18 32 40 22 44 C12 40 14 22 22 16Z", "#4a4450") + look(12, -8, 5.8, "#6a5a50", INK)), behind="".join(line(f"M150 206 C{116 - k * 4} {120 - k * 12} {60 - k * 6} {110 - k * 8} {34 - k * 8 + k * k} {196 - k * 14}", 15, c) for k, c in enumerate(("#26242c", "#3a4a50", "#26242c", "#3f5058")))),
    "duck-white": bird(WHITE, None, beak=("#f0983a", 34, 17, 0), legs=("#f0983a", 26), neck=26, big=1.2, tail=(40, 16), tail_c="#ffffff"), "duck-brown": bird("#a88058", "#c9a880", beak=("#d9a04a", 34, 17, 0), legs=("#e0883a", 26), neck=40, big=1.14, tail=(40, 14), marks=freckles(STANDING[:3], 4, (.6, .2, -.2), 3.4, "#6a4a30")),
    "muscovy": bird("#26302e", "#fbf6ea", WHITE, beak=("#e0a49a", 30, 16, .1), legs=("#4a4440", 26), neck=20, big=1.2, tail=(64, 18), wing="#2f4a42", bar=E(-40, -8, 34, 11, "#fbf6ea"), over=E(18, -8, 17, 14, "#d8383a") + "".join(E(x, y, 5, 5, "#e8584a") for x, y in ((30, -18), (34, 0), (6, 2), (22, -22))) + look(14, -8, 5.4, "#e8c04a", INK), marks=D("M262 176 L340 160 V40 H262Z", "#fbf6ea")),
    "goose-white": bird(WHITE, None, beak=("#f0903a", 30, 20, 0), legs=("#f0903a", 40), neck=72, big=1.22, tail=(42, 16), tail_c="#ffffff"),
    "chinese-goose": bird("#a08a74", "#efe6d6", "#e6d9c4", beak=("#33292a", 30, 20, 0), legs=("#e0803a", 40), neck=84, big=1.18, tail=(42, 16), over=E(26, -24, 13, 12, "#33292a"), hood=D("M-44 -44 H16 C6 -24 -10 -8 -14 40 H-44Z", "#7a5a42")),
    "white-turkey": bird(WHITE, None, "#a8c8dc", beak=("#d9c08a", 20, 13, .4), legs=("#e0a090", 50), neck=26, tail=(0, 1), over=D("M18 12 C32 16 30 48 20 56 C8 48 8 24 18 12Z", "#d8303c") + D("M30 -4 C44 0 42 26 36 30 C30 22 28 8 30 -4Z", "#d8303c"), behind="".join(at(150, 190, a, D("M-15 0 L-17 -118 C-10 -132 10 -132 17 -118 L15 0Z", "#ffffff" if i % 2 else "#e8e2d6") + line("M0 -10 V-116", 2, "#cfc6b8")) for i, a in enumerate(range(-120, 41, 16)))),
    "fantail": bird(WHITE, None, beak=("#e0a89a", 14, 11, .1), legs=("#d8505a", 24), tail=(0, 1), behind="".join(at(150, 196, a, D("M-12 0 L-15 -86 C-8 -98 8 -98 15 -86 L12 0Z", "#ffffff" if i % 2 else "#e6e4e2")) for i, a in enumerate(range(-110, 31, 14)))),
    "ring-dove": bird("#e6cfb0", "#f3e6d2", beak=("#4a3a34", 16, 9, .1), legs=("#c8505a", 24), tail=(92, 14), marks=PUTER, eye="#c83a34"),
    "japanese-quail": bird("#a07c50", "#e0b98a", beak=("#5a4a40", 12, 10, .2), legs=("#d9a884", 24), tail=(18, 14), marks=freckles(STANDING[:4], 3, (.7, .4, .1, -.2), 3, "#4a3424") , hood=line("M-30 -18 C-8 -28 12 -26 28 -14", 5, "#f3e3c0") + line("M-26 6 C-6 4 10 6 24 8", 4, "#5a3a26"), bar=bars_(range(-90, -10, 14), -12, 14, "#f0dcb4", 3)),
    "canary-yellow": bird("#f7d63a", None, beak=("#f0b8a0", 12, 13, 0), legs=("#e0a89a", 26), tail=(66, 12)), "canary-orange": bird("#f0843a", None, beak=("#f0b8a0", 12, 13, 0), legs=("#e0a89a", 26), tail=(66, 12)),
    "silk-moth": moth("#f6eedc", "#fbf6ea", "#fbf6ea", line("M30 -40 C60 -30 80 -16 96 6", 3, "#d9c8a4"), fat=1.35),
    "honey-bee": buzzer("#e0a03a", "#a8783c", "".join(D(f"M{x} -40 h13 v80 h-13Z", INK) for x in (-54, -28, -2, 24)), fuzzy=E(0, 0, 24, 20, "#c99a58")),
    # ---- the city
    "brown-rat": beast(fur("#8f735a"), "#d9cbb8", RAT, (15, 17, .1), 8, .96, tail_c=fur("#d9a094"), nose_="#e0988e", over=whiskers(44, 8, 26, "#fff6e8"), eye="#1a100c", tall=-16, s=1.12),
    "hooded-rat": beast(WHITE, None, RAT, (15, 17, .1), 8, .96, D("M110 150 H240 V178 C200 190 150 186 104 190Z", "#4a3e3a") + D("M262 130 H330 V250 H270Z", "#4a3e3a"), tail_c=fur("#e8b0a4"), face=D("M-40 -40 H60 V4 C20 6 0 20 -10 34 H-40Z", "#4a3e3a"), nose_="#e0988e", eye="#1a100c", tall=-16, s=1.12),
    "house-gecko": lizard(fur("#d9b896"), "#f6e8d4", dots(LIZARD, 5, 6, "#b08e6c", .3, 1), iris="#6a5a40", nail="#d9b896", fat=.86),
    "myna": bird("#5f4030", "#8a5f44", "#24201f", beak=("#f7c832", 22, 13, 0), legs=("#f0c03a", 38), tail=(70, 14), tail_c="#26201e", tips="#26201e", bar=E(-74, 14, 22, 8, "#ffffff"), over=D("M2 -12 L-26 -2 L-10 8 L20 2Z", "#f7c832") + look(12, -8, 5.6, "#8a5a3a", INK)),
    "house-crow": bird("#26252c", None, beak=(INK, 32, 19, .3), legs=(INK, 38), tail=(78, 17), marks=D("M236 100 H340 V170 C300 200 264 210 236 196Z", "#8f8c90"), hood=D("M-44 -10 L-16 -4 L-12 40 H-44Z", "#8f8c90")),
    "tree-sparrow": bird("#a87a50", "#e8e0d2", "#fbf6ea", beak=(INK, 14, 14, 0), legs=("#c99a84", 26), tail=(62, 13), hood=D(CAP, "#8a4a2c") + E(-6, 10, 9, 10, INK) + D("M8 20 H34 V40 H4Z", INK), bar=bars_(range(-90, -8, 16), -14, 16, "#4a3222", 5)),
    "zebra-dove": bird("#a89888", "#e6c8c0", "#9fb0bc", beak=("#8a9aa8", 16, 8, .1), legs=("#c8707a", 22), tail=(100, 12), marks=bars_(range(228, 312, 12), 124, 200, "#5a5048", 3), bar=bars_(range(-96, -6, 13), -14, 14, "#5a5048", 3)),
    "parakeet": bird("#7fc84a", None, beak=("#d8303a", 16, 25, .6), legs=("#8f9aa8", 22), tail=(130, 9), tail_c="#4fa0a8", hood=line("M-22 -26 C-34 0 -10 24 22 22", 6, "#e8708a") + D("M8 18 H36 V32 H4Z", INK), eye="#e8c04a"),
    "lovebird": bird("#6fc24a", None, "#f08a7a", beak=("#efdcb4", 14, 24, .6), legs=("#9aa4a8", 20), tail=(36, 14), tail_c="#3f8fd0", hood=D("M-44 -40 H-14 C-24 -10 -20 20 -10 40 H-44Z", "#6fc24a"), marks=D("M262 130 H330 V176 C300 186 276 176 262 160Z", "#f0a08c")),
    "white-ibis": bird(WHITE, None, "#2a2628", beak=("#2a2628", 70, 9, .3), legs=("#4a3e40", 58), neck=40, tail=(40, 12), tips="#26242a", marks=D("M286 150 H340 V60 H270Z", "#2a2628")),
    "black-kite": flier("#5f4836", "#6f5540", "#8a745c", ("#3a3230", 14, 13, .6), "#26201e", "#33271f", tail=(74, 6, 16), tail_c="#7a5c42", marks=D("M112 -60 H140 V0 H116Z", "#a88a68")),
    "spotted-dove": bird("#a08a78", "#d9b8b0", "#c9b4b4", beak=("#4a4440", 16, 8, .1), legs=("#c8606a", 22), tail=(104, 13), marks=D("M236 146 C250 160 268 166 290 160 L300 122 L262 116Z", INK) + spots([(252, 146, 3), (264, 154, 3), (278, 154, 3), (262, 138, 3), (276, 142, 3), (288, 146, 3), (272, 128, 3), (286, 132, 3)], "#ffffff"), bar=freckles([(-100, 6, 14), (-50, 0, 24), (-10, 0, 20)], 5, (.4, -.4), 3, "#5a4a40")),
    "bulbul": bird("#8a7660", "#e0d8ca", "#26221f", beak=(INK, 18, 11, .1), legs=(INK, 28), tail=(86, 13), marks=E(150, 222, 26, 14, "#f0a83a"), hood=D("M-34 40 C-30 12 0 6 40 8 V40Z", "#efeae0"), crest_=D("M-28 -14 L-30 -40 L2 -30Z", "#26221f"), low=1.05),
    "java-sparrow": bird("#8fa0b0", "#d9b0b4", "#26242a", beak=("#e8506a", 22, 23, 0), legs=("#f0a0a0", 26), tail=(56, 13), tail_c="#26242a", hood=E(-6, 10, 17, 13, "#ffffff"), over=look(12, -8, 5.8, "#d8383a", "#e8707a")),
    "housefly": buzzer("#5a5a60", "#77777c", line("M-40 -14 H40 M-44 0 H44 M-40 14 H40", 5, "#33333a"), "#4a4448", (66, 28), line("M-20 -14 H20 M-24 -4 H24 M-24 6 H24 M-20 16 H20", 3, "#33333a")).replace("#6a3428", "#b8342c"),
    "house-spider": spider(fur("#a07a54"), "#8a6844", "".join(E(x, k * 12, 9, 6, "#5a4230") for x in (-34, -10, 14) for k in (-1, 1)), fur("#8f6c4a"), "", .9, thin=8, reach=1.1),
    "house-shrew": beast(fur("#8f8c90"), "#c9c4c2", ((86, 230, 9), (50, 242, 6), (14, 238, 3)), (11, 12, .1), 24, .9, nose_="#e0988e", over=whiskers(56, 8, 26, "#fff6e8"), eye="#1a100c", tall=-20, s=1.12),
    "leopard-gecko": lizard(fur("#f3c94a"), "#fdf3dc", dots(LIZARD, 4, 5, "#3a2e28", .5, 1) + dots(LIZARD, 4, 6, "#3a2e28", 0, 3) + dots(LIZARD, 4, 5, "#3a2e28", -.4, 1), face=spots([(-16, -8, 4), (0, -18, 4), (-2, 2, 3), (34, -4, 3)], "#3a2e28"), iris="#b8a88a", nail="#f3c94a", fat=.98),
}
DRAWN |= HOME

post = lambda x, y, w, c: D(f"M{x} {y} h{w} V306 h{-w}Z", c)  # noqa: E731
panes = lambda xs, ys, w, h, c="#9fd4ea": "".join(D(f"M{x} {y} h{w} v{h} h{-w}Z", c) + line(f"M{x + w / 2:.0f} {y} v{h} M{x} {y + h / 2:.0f} h{w}", 3, "#ffffff") for x in xs for y in ys)  # noqa: E731
SCENERY |= {
    "barn": D("M70 306 V150 L110 70 L224 24 L338 70 L378 150 V306Z", "#c8433a") + D("M224 24 L338 70 L378 150 V306 H300 V120Z", "#a8322c") + line("M60 154 L106 64 L224 16 L342 64 L388 154", 14, "#6a4a42") + D("M160 306 V186 H288 V306Z", "#8a2a26") + line("M160 306 V186 H288 V306 M160 186 L288 306 M288 186 L160 306", 9, "#fbf6ea") + D("M192 84 H256 V138 H192Z", "#5a2420") + line("M192 84 H256 V138 H192Z", 8, "#fbf6ea"),
    "hay-bale": bole("M100 306 C70 290 70 170 110 156 H310 C360 160 364 296 320 306Z", "#e0b84e", line("M150 170 H290 M170 196 H330 M150 224 H310 M170 252 H330 M160 280 H300", 4, "#b88f34")) + E(118, 231, 42, 75, "#efcf72") + "".join(f'<ellipse cx="118" cy="231" rx="{r * .56:.0f}" ry="{r}" fill="none" stroke="#c09638" stroke-width="4"/>' for r in (58, 40, 22)),
    "fence": "".join(D(f"M{x} 306 V176 L{x + 15} 158 L{x + 30} 176 V306Z", "#b98a5c") + D(f"M{x + 20} 306 V164 L{x + 30} 176 V306Z", "#94693f") for x in (50, 208, 366)) + "".join(D(f"M24 {y} H424 v20 H24Z", "#c99a6a") + D(f"M24 {y + 14} H424 v6 H24Z", "#94693f") for y in (192, 246)),
    "apple-tree": bole("M196 306 C208 270 208 230 200 190 L164 160 L176 150 L216 178 L236 176 L276 146 L286 158 L250 194 C244 240 248 276 258 306Z", "#7a5334") + crown([(130, 140, 60, 42), (318, 138, 60, 42), (170, 84, 66, 46), (280, 82, 66, 46), (224, 120, 78, 46)], "#6fae48") + "".join(E(x, y, 12, 12, "#d8342c") + E(x - 4, y - 4, 3.5, 3, "#ffb0a4") for x, y in ((110, 140), (160, 100), (150, 156), (206, 74), (222, 134), (262, 104), (300, 66), (296, 144), (346, 130), (196, 112))),
    "corn": "".join(at(224 + k * 66, 304 - 304, 0, stalk([(0, 304), (2, 160), (0, 40)], 9, "#7aa844") + "".join(foliage(0, y, r, 96, 17, c, bend=b) for y, r, c, b in ((250, -50, "#5f9a3c", 24), (220, 52, "#78b34c", -24), (150, -44, "#78b34c", 24), (120, 46, "#5f9a3c", -24))) + "".join(line(f"M0 48 L{d} 4", 5, "#d9b85a") for d in (-20, -8, 6, 20)) + at(12, 176, 18, E(0, 0, 14, 34, "#f3c93a") + dots([(0, -30, 8), (0, 0, 12), (0, 30, 8)], 3, 2.6, "#d9a428", .3) + D("M-16 -4 C-18 24 -6 40 0 42 C8 38 18 24 16 -2 C8 14 -6 14 -16 -4Z", "#8fc25a"))) for k in (-1, 1, 0)),
    "town-house": D("M90 306 V130 H358 V306Z", "#f0c98a") + D("M270 130 H358 V306 H270Z", "#dcb070") + D("M66 136 L224 28 L382 136Z", "#b8503c") + D("M224 28 L382 136 H300Z", "#963c2c") + D("M300 50 h30 v56 l-30 -20Z", "#8a5a48") + D("M196 306 V208 H252 V306Z", "#4a7a6a") + E(242, 260, 4, 4, "#f3d048") + panes((114, 284), (162, 232), 50, 44),
    "street-lamp": post(216, 60, 16, "#4a545e") + D("M204 306 L210 270 H238 L244 306Z", "#3a434c") + E(224, 40, 40, 40, "#fff0a044") + D("M198 60 L206 14 H242 L250 60Z", "#ffe48a") + D("M196 16 L224 -6 L252 16Z", "#3a434c") + D("M196 58 H252 V68 H196Z", "#3a434c"),
    "traffic-light": post(214, 150, 20, "#5a646e") + bole("M182 160 V10 C182 2 188 -4 196 -4 H252 C260 -4 266 2 266 10 V160 C266 168 260 172 252 172 H196 C188 172 182 168 182 160Z", "#3a434c") + E(224, 30, 23, 23, "#e8483c") + E(224, 84, 23, 23, "#f7c83a") + E(224, 138, 23, 23, "#58b85a"),
    "bench": "".join(D(f"M{x} 306 L{x + 6} 160 h16 L{x + 28} 306 h-14 L{x + 14} 250 L{x + 12} 306Z", "#4a545e") for x in (70, 350)) + "".join(D(f"M40 {y} H408 v18 H40Z", "#b87a48") + D(f"M40 {y + 13} H408 v5 H40Z", "#8a5632") for y in (164, 192, 236)),
    "hydrant": bole("M176 306 V286 H186 V150 C186 112 262 112 262 150 V286 H272 V306Z", "#d8402f", line("M186 160 H262 M186 270 H262", 7, "#a82c20")) + D("M212 118 V98 H236 V118Z", "#a82c20") + E(224, 208, 24, 24, "#f3d048") + E(224, 208, 11, 11, "#a87a20") + D("M160 192 h28 v32 h-28Z M260 192 h28 v32 h-28Z", "#b83426"),
}
