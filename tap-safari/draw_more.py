"""More animals drawn for the game, one tool per body type, and the scenery of the later places. Same canvas and rules as draw.py."""
from draw import *  # noqa: F403 -- first, it puts the card tools on the path
from draw import INK, bole, cat, crown, grass, rosettes  # noqa: F401
from _group import pieces

CAT = [(92, 158, 34), (140, 156, 46), (200, 158, 47), (262, 150, 50), (312, 138, 42)]


def freckles(points, step, rows, r, ink=INK, stretch=1.3):
    return "".join(dots(points, step, r, ink, o, 2 + i % 2 * 2, 40, stretch) for i, o in enumerate(rows))


def legs_dotted(ink=INK, r=3.6):
    dot = lambda pts: spots([(x, y, r) for x, y in pts], ink)  # noqa: E731
    return dot([(136, 206), (150, 230), (148, 250)]), dot([(318, 206), (330, 228), (336, 250)]), dot([(100, 180), (118, 190), (102, 206), (124, 212), (114, 232), (108, 252)]), dot([(262, 176), (282, 184), (268, 202), (284, 216), (274, 236), (284, 252)])


def dog(coat, belly, tip=None, socks=None, ears=(14, 34), marks="", bushy=14, muzzle=None, long=1, iris="#8a5a24", inner="#c98f7a", s=1.0, over=""):
    """Fox, wolf or wild dog standing: slim body, thin legs, pointed ears, long muzzle. long > 1 gives taller legs."""
    up = 34 * (long - 1)
    body = [(104, 178 - up, 25), (148, 172 - up, 35), (204, 172 - up, 36), (256, 164 - up, 36), (290, 150 - up, 27)]
    end = fur(socks) if socks else None
    sock = lambda x: f'<path d="M{x - 40} 246 H{x + 50} V300 H{x - 40}Z" fill="{socks}"/>' if socks else ""  # noqa: E731
    return (tailed("tail", [(96, 172 - up, 9), (62, 194 - up, bushy), (42, 224 - up, bushy * 1.05), (32, 254 - up, 6)], coat, f'<path d="M0 {236 - up} H70 V290 H0Z" fill="{tip}"/>' if tip else "")
            + paw("hf", [(134, 190 - up), (154, 234 - up * .5), (144, 262), (156, 290)], 16, far(coat), end=far(end) if end else None) + paw("af", [(274, 178 - up), (290, 234), (298, 290)], 16, far(coat), end=far(end) if end else None)
            + trunk("body", body, coat, belly, marks)
            + paw("h", [(116, 184 - up), (138, 230 - up * .5), (118, 262), (126, 292)], 24, coat, sock(124), end=end) + paw("a", [(254, 176 - up), (258, 234), (258, 292)], 22, coat, sock(258), end=end)
            + at(318, 122 - up, 6, ear("e2", 8, -26, 16, ears[0] * .9, ears[1] * .92, far(coat), inner, .6 if ears[1] > 28 else .1)
                 + shaded("head", "M-40 -4 C-40 -30 -14 -40 10 -32 C26 -26 36 -16 48 -7 C60 -2 76 2 78 9 C76 19 60 22 46 21 C30 32 4 34 -14 28 C-32 24 -40 10 -40 -4Z", *coat, f'<path d="M14 8 C28 2 50 2 82 6 V36 H-20 C0 32 10 20 14 8Z" fill="{muzzle or belly}"/>' + over)
                 + ear("e", -16, -26, -16, *ears, coat, inner, .6 if ears[1] > 28 else .1) + look(22, -9, 5.4, iris, INK) + nose(77, 6, 6, "#17100c") + line("M70 17 C58 22 48 21 40 16", 2, INK), s))


def bear(coat, muzzle, marks="", front=None, eyes="", face="", ears=None, claws="#e6dcc8", s=1.0):
    """A bear on all fours: heavy round body, thick flat-footed legs, short tail. `front` colours the legs."""
    limb_ = front or coat
    body = [(88, 172, 44), (134, 160, 58), (200, 156, 62), (258, 154, 60), (302, 156, 44)]
    return (paw("hf", [(126, 196), (144, 242), (146, 290)], 32, far(limb_), claws=claws) + paw("af", [(288, 192), (308, 240), (312, 290)], 32, far(limb_), claws=claws)
            + f'<circle cx="48" cy="158" r="13" fill="{coat[1]}"/>' + trunk("body", body, coat, None, marks)
            + paw("h", [(102, 192), (112, 242), (106, 292)], 42, limb_, claws=claws) + paw("a", [(260, 190), (262, 242), (260, 292)], 39, limb_, claws=claws)
            + at(342, 140, 6, ear("e2", 4, -36, 10, 13, 20, far(ears or coat), None) + shaded("head", "M-48 -2 C-50 -36 -22 -52 8 -44 C28 -38 40 -26 50 -12 C64 -8 78 0 78 12 C78 26 62 34 46 32 C30 46 4 48 -16 40 C-38 34 -48 18 -48 -2Z", *coat, f'<path d="M34 -18 C28 2 32 22 44 40 H90 V-18Z" fill="{muzzle}"/>' + face)
                 + ear("e", -20, -34, -16, 15, 22, ears or coat, None) + eyes + look(20, -12, 5, "#4a2c18", INK) + nose(75, 2, 8, "#17100c") + line("M70 20 C60 26 50 25 42 20", 2.4, INK), s))


LIGHT = [(88, 150, 27), (134, 146, 39), (190, 146, 41), (242, 144, 39), (278, 136, 29)]
HEAVY = [(80, 160, 38), (130, 152, 53), (196, 148, 58), (256, 146, 55), (298, 144, 42)]


def hoofed(coat, belly, horns="", back_horns="", marks="", legs_=None, face="", tail=None, heavy=False, head=(334, 62, 8, .94), neck=None, mane="", ears=(8, 26), muzzle=None, under="", tuft=INK, over="", leg_marks="", knees=""):
    """Antelope, horse, deer or wild cow standing. `horns` are drawn on the head in its own coordinates, (0, 0) being its middle."""
    body, leg_ = HEAVY if heavy else LIGHT, legs_ or coat
    neck = neck or ([(280, 146, 42), (318, 122, 32), (340, 104, 28)] if heavy else [(264, 136, 32), (300, 98, 21), (320, 68, 16)])
    w, k = (30, 1.15) if heavy else (22, 1.05)
    x, y, r, s = head
    return (tailed("tail", [(62, 140, 6), (46, 170, 4), (44, 204, 3)], coat) + (f'<path d="M44 194 C34 212 34 230 40 244 C52 232 54 212 47 196Z" fill="{tuft}"/>' if tail is None else tail)
            + hoof("hf", [(114, 164), (136, 216), (122, 254), (128, 286)], w * .74, far(leg_), size=k) + hoof("af", [(262, 160), (280, 222), (276, 254), (278, 286)], w * .72, far(leg_), size=k) + under
            + trunk("body", body, coat, belly, marks) + shaded("neck", tube(*neck), *coat, knees) + mane
            + hoof("h", [(98, 160), (118, 216), (98, 254), (104, 288)], w * 1.15, leg_, leg_marks, size=k) + hoof("a", [(240, 160), (244, 222), (240, 254), (242, 288)], w, leg_, leg_marks, size=k)
            + at(x, y, r, back_horns + at(-14, -12, 40, ear("e2", 0, 0, 0, *ears, far(coat), "#d9a592", .6))
                 + shaded("head", "M-34 -8 C-34 -28 -12 -34 8 -26 C28 -18 48 -12 62 -4 C74 4 74 20 62 24 C46 28 30 24 14 26 C-4 30 -22 28 -30 16 C-36 8 -36 0 -34 -8Z", *coat, (f'<path d="M46 -16 C40 2 42 14 50 32 H84 V-16Z" fill="{muzzle}"/>' if muzzle else "") + face)
                 + at(-22, -12, -52, ear("e", 0, 0, 0, *ears, coat, "#d9a592", .6)) + horns + look(10, -9, 4.8, "#2a1810", INK) + f'<ellipse cx="63" cy="5" rx="3" ry="4" fill="{INK}"/>' + line("M64 19 C54 20 48 18 40 13", 2, INK) + over, s))


BONE = ("#8a7a68", "#5a4c40", "#3a3029")
twist = lambda n, pts, c=BONE: curved(n, pts, c, "#2a221c")  # noqa: E731
antler = lambda x, k, c="#a8845c": line(f"M{x} -22 C{x - 16 * k} -50 {x - 10 * k} -84 {x + 14 * k} -104 M{x - 8 * k} -56 l{26 * k} -18 M{x - 6 * k} -78 l{-20 * k} -18 M{x - 4 * k} -34 l{26 * k} -8", 7, c)  # noqa: E731
bars_ = lambda xs, y0, y1, c, w=4: line(" ".join(f"M{x} {y0} q-8 {(y1 - y0) // 2} 0 {y1 - y0}" for x in xs), w, c)  # noqa: E731
shag = lambda x0, x1, y, h, c, n: "".join(f'<path d="M{x0 + (x1 - x0) * i / n - 13:.0f} {y} L{x0 + (x1 - x0) * i / n - 2:.0f} {y + h + i % 3 * 8} L{x0 + (x1 - x0) * i / n + 13:.0f} {y}Z" fill="{c[i % 2]}"/>' for i in range(n + 1))  # noqa: E731
upmane = lambda c: f'<path d="M242 116 L240 98 L254 100 L252 82 L266 84 L266 66 L280 68 L282 50 L294 52 L298 34 L308 38 L316 18 L326 34 L318 62 L286 98 L262 126Z" fill="{c}"/>'  # noqa: E731
panda_eye = f'<ellipse cx="19" cy="-10" rx="13" ry="16" fill="{INK}" transform="rotate(24 19 -10)"/>'
WHITE, BLACK = ("#ffffff", "#f3efe6", "#cfcac0"), fur("#2c2826")


def asian_elephant():
    out = []
    for p in pieces("elephantidae")[3:]:
        out.append(at(318, 70, 0, at(-318, -70, 0, p), .66) if "ear-lit" in p or 'id="ear"' in p else p)
    return "".join(out)


def wolf_patches():
    spot_ = lambda x, y, r, c: f'<path d="M{x - r} {y} C{x - r} {y - r} {x + r * .6} {y - r * 1.2} {x + r} {y - r * .2} C{x + r * 1.2} {y + r} {x - r * .4} {y + r * 1.2} {x - r} {y}Z" fill="{c}"/>'  # noqa: E731
    return "".join(spot_(*a) for a in [(120, 150, 20, "#d9a04a"), (160, 178, 18, "#f3ead8"), (196, 146, 22, "#d9a04a"), (230, 176, 19, "#d9a04a"), (258, 148, 15, "#f3ead8"), (136, 186, 12, "#d9a04a"), (212, 190, 12, "#f3ead8")])


MORE = {
    # cats
    "jaguar": cat(fur("#e3a548"), "#fbeed6", rings([(74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6)], 6, 3, INK, 4), rosettes(CAT, 5, ((.66, 0, -.45), (.32, -.2)), 11, INK, "#b9782c") + freckles(CAT, 10, (.6, .05, -.4), 2.6), legs_dotted(r=5),
                  face=freckles([(-40, -14, 14), (0, -26, 16), (20, -28, 10)], 6, (.6, -.2, -.8), 3.4)),
    "snow-leopard": cat(fur("#d3d0c6"), "#f8f6f0", rings([(78, 146, 14), (42, 178, 14), (28, 220, 13), (12, 246, 11)], 6, 3, "#5a5652", 2), rosettes(CAT, 5, ((.66, 0, -.45), (.32, -.2)), 9.5, "#5f5a55", "#b0aba0"), legs_dotted("#5f5a55", 4.4),
                        face=freckles([(-40, -14, 14), (0, -26, 16), (20, -28, 10)], 6, (.6, -.2, -.8), 3, "#5f5a55"), iris="#9ab0a0"),
    "puma": cat(fur("#c9965e"), "#f3e4cc", '<path d="M0 224 H34 V250 H0Z" fill="#5a3f2c"/>', face='<path d="M34 0 q8 -4 12 4 q-4 10 -14 10Z" fill="#5a3f2c"/>'),
    "clouded-leopard": cat(fur("#cfae76"), "#f6ead0", rings([(74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6)], 5, 2, INK, 4), "".join(at(x, y, r, f'<path d="M-20 -14 C0 -24 22 -16 22 2 C20 20 -10 22 -20 10Z" fill="#a37f4c" stroke="{INK}" stroke-width="4.500" stroke-dasharray="26 6"/>') for x, y, r in [(108, 146, 10), (152, 140, 0), (200, 142, 8), (248, 134, -6), (176, 176, 4), (228, 176, 0), (290, 128, 10)]), legs_dotted(r=4.6), face=line("M-20 -8 C-10 -14 4 -14 14 -10 M-22 6 C-8 2 4 6 12 10", 3, INK)),
    "caracal": cat(fur("#c98450"), "#f6e6d2", over=line("M-24 -56 L-34 -84 M10 -54 L18 -80", 6, INK), face=line("M14 -26 L30 -34", 3, INK), inner="#3a2a22"),
    "lynx": cat(fur("#c4a47a"), "#f5ecdc", f'<path d="M0 0 H60 V260 H0Z" fill="{INK}"/>', freckles(CAT, 5, (.6, .2, -.2), 4, "#6a4c34"), legs_dotted("#6a4c34"), over=line("M-24 -56 L-32 -80 M10 -54 L16 -78", 5, INK) + '<path d="M-22 30 L-26 62 L-10 46 L-2 64 L8 42Z" fill="#f5ecdc"/>', tail_joints=[(74, 146, 9), (54, 156, 9), (42, 168, 8)]),
    "serval": cat(fur("#e0b060"), "#fbf0dc", rings([(74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6)], 6, 3, INK, 4), freckles(CAT, 5, (.66, .3, -.05, -.4), 5), legs_dotted(r=4.4), over=at(-20, -34, -12, ear("e3", 0, 0, 0, 16, 48, fur("#e0b060"), "#e9b9a6"))),
    # dogs
    "red-fox": dog(fur("#d9682c"), "#fbf3e8", "#fbf3e8", "#2e211b", (15, 38), bushy=19),
    "arctic-fox": dog(WHITE, "#ffffff", None, None, (13, 22), bushy=20, inner="#d9cfc6", iris="#6a4a24"),
    "jackal": dog(fur("#cf9a5a"), "#f6ead6", INK, None, (15, 40), '<path d="M96 120 H296 L286 150 C240 166 160 166 104 172Z" fill="#4a4642"/>' + freckles(LIGHT, 6, (.7, .5), 2.4, "#d9d4ca"), 12),
    "wild-dog": dog(fur("#3f342e"), "#5a4a3e", "#fbf6ea", "#e9dcc4", (19, 34), wolf_patches(), 12, "#1e1815", inner="#6a584c", over='<path d="M-10 -40 C10 -36 14 -20 2 -4 C-8 12 -30 20 -44 14 V-40Z" fill="#c99a52"/>'),
    "dingo": dog(fur("#d99a50"), "#f8ead0", "#fbf3e4", "#fbf3e4", (14, 34), bushy=12),
    "coyote": dog(fur("#a89478"), "#efe4d0", INK, None, (15, 40), '<path d="M96 120 H296 L288 142 C240 152 160 150 104 158Z" fill="#6f6250"/>', 15),
    "maned-wolf": dog(fur("#d47a3a"), "#e8a468", "#fbf3e4", INK, (17, 50), '<path d="M240 90 H310 V140 C290 128 262 126 236 134Z" fill="#241a16"/>', 13, long=1.9, muzzle="#2e211b"),
    "dhole": dog(fur("#b8602c"), "#efd0a8", INK, None, (15, 30), bushy=15),
    # bears
    "polar-bear": bear(WHITE, "#ece6da"), "black-bear": bear(BLACK, "#b08a62"),
    "panda": bear(WHITE, "#f6f2ea", '<path d="M236 60 H330 V240 H236 C250 190 250 120 236 60Z" fill="#2c2826"/>', BLACK, panda_eye, ears=BLACK),
    "sun-bear": bear(fur("#332c29"), "#d9a868", '<path d="M284 170 C300 190 318 190 330 172 L336 196 C318 216 292 212 280 192Z" fill="#f0b552"/>', s=.96),
    "moon-bear": bear(BLACK, "#8a6e54", '<path d="M284 166 C300 188 318 188 330 168 L336 188 C318 210 292 206 280 186Z" fill="#f6efdc"/>', ears=BLACK),
    # antelopes, horses, deer and wild cattle
    "impala": hoofed(fur("#c9803f"), "#fbf0de", twist("i1", [(-6, -24, 7), (-22, -52, 6), (-8, -80, 4.5), (-18, -106, 1.5)]), twist("i2", [(4, -24, 6), (-4, -52, 5), (14, -78, 4), (6, -102, 1.5)]), marks='<path d="M80 150 C140 176 220 172 290 150 V190 H80Z" fill="#e0ab70"/>'),
    "kudu": hoofed(fur("#a08672"), "#cbb8a4", twist("i1", [(-6, -24, 8), (-34, -46, 7.5), (-10, -76, 6.5), (-38, -104, 5), (-18, -136, 1.5)]), twist("i2", [(4, -24, 7), (-10, -48, 6.5), (14, -76, 5.5), (-8, -104, 4), (12, -130, 1.5)]), marks=bars_(range(110, 270, 26), 104, 176, "#f3ece0"), face=line("M4 -22 L22 -4", 4, "#f3ece0"), over='<path d="M-20 24 L-14 52 L-4 30 L4 48 L12 26Z" fill="#6a5444"/>'),
    "eland": hoofed(fur("#c99a66"), "#e6cba4", twist("i1", [(-6, -26, 9), (-24, -56, 7), (-44, -88, 1.5)]), twist("i2", [(4, -26, 8), (-6, -56, 6), (-22, -86, 1.5)]), marks=bars_(range(120, 260, 30), 96, 170, "#e9d8bc"), heavy=True, head=(350, 92, 8, 1), knees='<path d="M276 160 L330 130 L322 190Z" fill="#a87c4e"/>'),
    "sable": hoofed(fur("#3a2c26"), "#f6eee0", twist("i1", [(-4, -26, 9), (-14, -66, 8), (-52, -96, 6), (-92, -96, 1.5)]), twist("i2", [(4, -26, 8), (0, -62, 7), (-34, -92, 5), (-72, -96, 1.5)]), mane=upmane("#1e1613"), face='<path d="M-10 -26 L30 4 L44 24 L20 30 C10 10 -10 -2 -30 -8Z" fill="#f6eee0"/><path d="M-4 -24 L44 0 L46 14 L-14 -14Z" fill="#241a16"/>'),
    "okapi": hoofed(fur("#5f3a2c"), None, "".join(line(f"M{x} -24 L{x - 6} -42", 7, "#5f3a2c") for x in (-8, 4)), legs_=fur("#efe6da"), leg_marks="".join(f'<path d="M40 {y} q80 14 260 0 v9 q-180 14 -260 0Z" fill="#33211b"/>' for y in range(168, 246, 18)), face='<path d="M-40 -6 C-10 4 20 0 80 -20 V40 H-40Z" fill="#d9cdbf"/>', muzzle="#33211b", ears=(12, 32), marks='<path d="M60 150 C100 176 130 196 150 200 H60Z" fill="#efe6da"/>'),
    "wild-horse": hoofed(fur("#c9a066"), "#ecd9b4", mane=upmane("#4a3424"), legs_=fur("#8a6644"), ears=(7, 22), muzzle="#efe2c8", tail='<path d="M56 134 C30 160 28 210 38 246 C54 226 58 180 68 146Z" fill="#4a3424"/>'),
    "wild-ass": hoofed(fur("#a9a39c"), "#f2ede4", mane=upmane("#3a3430"), legs_=fur("#efe9de"), leg_marks="".join(f'<path d="M40 {y} q80 10 260 0 v5 q-180 10 -260 0Z" fill="#3a3430"/>' for y in range(200, 268, 14)), ears=(9, 42), muzzle="#f2ede4"),
    "guanaco": hoofed(fur("#c48a56"), "#fbf3e4", neck=[(266, 138, 32), (298, 98, 22), (310, 50, 18), (318, 28, 16)], head=(330, 20, 4, .78), legs_=fur("#d9ae80"), ears=(8, 30), face='<path d="M-40 -40 H80 V40 H-40Z" fill="#8a837c"/>', tail='<path d="M66 128 C44 132 36 156 44 172 C58 172 68 156 72 142Z" fill="#c48a56"/>'),
    "moose": hoofed(fur("#5a4234"), None, "".join(at(x, -22, r, f'<path d="M-6 0 C-16 -20 -50 -20 -62 -44 L-46 -40 L-50 -62 L-34 -48 L-30 -72 L-18 -50 L-6 -68 L-2 -44 C6 -26 6 -10 4 0Z" fill="{c}"/>', k) for x, r, c, k in ((-4, -4, "#b89468", 1.15),)), "".join(at(8, -22, 10, '<path d="M-4 0 C-6 -10 -4 -26 2 -44 L6 -68 L18 -50 L30 -72 L34 -48 L50 -62 L46 -40 L62 -44 C50 -20 16 -20 6 0Z" fill="#96754e"/>', 1.1) for _ in (0,)), heavy=True, legs_=fur("#a89684"), head=(352, 88, 14, 1.12), over='<path d="M-16 26 C-14 50 -4 60 0 58 C6 48 4 34 4 26Z" fill="#46332a"/>', tail=""),
    "reindeer": hoofed(fur("#8a7360"), "#e9e0d2", antler(-4, 1), antler(8, 1, "#8a6a48"), knees='<path d="M250 60 H350 V190 H290 C296 150 276 110 250 100Z" fill="#efe8dc"/>', muzzle="#efe8dc", tail='<ellipse cx="60" cy="144" rx="13" ry="10" fill="#fbf6ec"/>'),
    "musk-ox": hoofed(fur("#4a372c"), None, curved("i1", [(4, -28, 13), (-20, -22, 12), (-26, 8, 8), (-8, 22, 5), (4, 12, 2)], ("#d9ccb4", "#b0a088", "#7d6e5a")), heavy=True, head=(346, 134, 16, 1), under=shag(70, 300, 190, 56, ("#2e211a", "#3a2a20"), 15), marks='<ellipse cx="176" cy="92" rx="52" ry="22" fill="#a08468"/>', legs_=fur("#d9ccb4"), tail=""),
    "yak": hoofed(fur("#33291f"), None, curved("i1", [(-4, -26, 9), (-30, -40, 8), (-34, -70, 5), (-20, -88, 1.5)], ("#d9ccb4", "#a89880", "#6f6250")), curved("i2", [(8, -26, 8), (30, -40, 7), (34, -66, 4), (24, -82, 1.5)], ("#b0a088", "#8a7c68", "#5a4e40")), heavy=True, head=(348, 130, 16, 1), under=shag(70, 300, 184, 64, ("#1e1712", "#2a211a"), 15), muzzle="#8a7c6c", tail='<path d="M56 130 C26 150 22 214 34 262 C58 244 60 180 68 146Z" fill="#1e1712"/>'),
    "banteng": hoofed(fur("#3a2a22"), None, curved("i1", [(-4, -26, 9), (-28, -40, 8), (-30, -68, 5), (-14, -84, 1.5)], BONE), curved("i2", [(8, -26, 8), (30, -42, 7), (32, -66, 4), (20, -80, 1.5)], BONE), heavy=True, head=(350, 100, 14, 1), legs_=("#fbf6ea", "#efe6d6", "#c9bca8"), marks='<path d="M30 110 C70 130 76 180 60 220 H30Z" fill="#fbf6ea"/>', muzzle="#efe6d6"),
    "mountain-goat": hoofed(WHITE, "#efe9dd", curved("i1", [(-4, -26, 6), (-12, -48, 5), (-26, -66, 1.5)], BONE), curved("i2", [(4, -26, 5), (0, -46, 4), (-12, -62, 1.5)], BONE), under=shag(90, 270, 172, 26, ("#e6dfd2", "#d9d2c4"), 11), over='<path d="M-22 22 L-18 54 L-8 36 L-2 52 L6 26Z" fill="#efe9dd"/>', tail=""),
    "bighorn": hoofed(fur("#a3805e"), "#f3eadc", curved("i1", [(-2, -28, 14), (-34, -34, 13), (-46, 0, 10), (-22, 22, 7), (-2, 12, 2)], ("#d9c09a", "#b0946c", "#7d6448"), "#6a543c"), muzzle="#f3eadc", tail='<ellipse cx="66" cy="152" rx="14" ry="22" fill="#fbf6ea"/>'),
    "saiga": hoofed(fur("#d9b27c"), "#f8efdd", twist("i1", [(-6, -26, 6), (-14, -52, 5), (-4, -78, 1.5)], ("#f0dcb8", "#d9bc8c", "#a88a5c")), twist("i2", [(4, -26, 5), (2, -50, 4), (12, -74, 1.5)], ("#d9bc8c", "#b89c6c", "#8a7048")), over='<path d="M36 -14 C56 -24 80 -4 78 20 C76 36 60 36 54 24 C46 12 36 4 36 -14Z" fill="#c99c68"/><ellipse cx="72" cy="26" rx="5" ry="4" fill="#3a2a20"/>'),
    "asian-elephant": asian_elephant(),
}
DRAWN |= MORE


def heather(c, leaf_):
    return "".join(stalk([(224 + k * 14, 304), (224 + k * 26, 230 + abs(k) * 8)], 4, leaf_) + "".join(f'<ellipse cx="{224 + k * 26 + j % 2 * 12 - 6}" cy="{226 + abs(k) * 8 - j * 9}" rx="8" ry="6" fill="{c[j % 2]}"/>' for j in range(8)) for k in range(-5, 6))


def bloom(colour, core, n=9, stem=130):
    return "".join(stalk([(224 + x * .3, 304), (224 + x, 304 - h)], 6, "#5a8a38") + foliage(224 + x * .4, 290, 60 * (1 if x > 0 else -1), 44, 18, "#6fa345", "lance", 0)
                   + "".join(at(224 + x, 304 - h, i * 360 / n, f'<ellipse cy="-20" rx="9" ry="17" fill="{colour}"/>') for i in range(n)) + f'<circle cx="{224 + x}" cy="{304 - h}" r="12" fill="{core}"/>' for x, h in ((-66, stem * .8), (62, stem * .9), (0, stem * 1.25)))


SCENERY |= {
    "crag": bole("M50 306 C60 240 92 210 104 150 L150 78 L186 116 L230 34 L288 128 L320 116 C340 180 380 230 398 306Z", "#8f959c", '<path d="M150 78 L186 116 L230 34 L262 88 L240 100 L226 84 L204 128 L180 124 L160 112 L136 120Z" fill="#f6f9fb"/>' + line("M136 160 L120 260 M226 140 L240 270 M300 170 L330 270", 4, "#6a7078")),
    "snowy-spruce": SCENERY["spruce"] + "".join(f'<path d="M224 {y - h} C{224 + w * .2:.0f} {y - h * .5:.0f} {224 + w * .5:.0f} {y - 34} {224 + w * .8:.0f} {y - 10} L{224 + w * .4:.0f} {y - 18} L{224 + w * .1:.0f} {y - 6} L{224 - w * .3:.0f} {y - 20} L{224 - w * .8:.0f} {y - 10} C{224 - w * .5:.0f} {y - 34} {224 - w * .2:.0f} {y - h * .5:.0f} 224 {y - h}Z" fill="#f8fbfd"/>' for y, w, h in ((262, 104, 70), (206, 88, 66), (152, 70, 60), (100, 50, 56), (56, 32, 96))),
    "snow-mound": bole("M50 306 C70 250 130 226 190 232 C240 200 330 220 360 262 C380 274 392 290 398 306Z", "#e6eff6"),
    "ice-block": bole("M80 306 L104 170 L170 120 L220 160 L280 96 L344 178 L372 306Z", "#bfe3f0", '<path d="M104 170 L170 120 L220 160 L190 306 H80Z" fill="#e6f6fb"/>' + line("M220 160 L240 300 M280 96 L300 240", 4, "#93c8dc")),
    "cotton-grass": grass(("#8fa86a", "#7a945a"), 9, 130, 80) + "".join(f'<circle cx="{224 + k * 88}" cy="{304 - 128 * (1 - abs(k) * .35)}" r="15" fill="#fdfdfb"/>' for k in (-.9, -.45, 0, .45, .9)),
    "heather": heather(("#c26ab0", "#a8529a"), "#6a7a4a"), "daisy": bloom("#ffffff", "#ffc21f"), "coneflower": bloom("#e07ab0", "#a8502c", 10, 140), "poppy": bloom("#e8412f", "#2a1a18", 5, 130),
    "sea-stack": bole("M130 306 C140 240 130 180 150 120 C160 84 220 70 258 92 C300 110 290 180 304 230 C312 262 322 280 326 306Z", "#8a7d72", line("M146 170 C200 180 240 176 294 166 M140 226 C200 238 260 236 306 226", 5, "#685d54") + '<path d="M150 116 C160 84 220 70 258 92 C276 100 284 118 286 130 C250 112 200 120 150 116Z" fill="#7fa04a"/>'),
    "driftwood": bole("M50 300 C100 270 160 282 220 262 C260 246 280 210 300 180 L314 186 C304 220 296 244 280 262 C320 262 370 250 396 236 L400 250 C360 284 280 296 220 300 C160 306 100 306 50 306Z", "#c9b7a0", line("M90 292 C150 280 200 284 260 268", 3, "#a08c74")),
    "marram": grass(("#b5bf7a", "#9aa862", "#cdd394"), 15, 170, 100, 6),
}
