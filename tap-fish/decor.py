"""Decorations drawn for the game: corals, seaweeds and other living things that stay put, standing on the sea floor. DECOR holds (motion, height or width in metres, drawing)."""
from draw_sea import *  # noqa: F403 -- first, it puts the card tools on the path


def tree(x, y, a, long, w, depth, colour, split=.45, shrink=.76, tip=None):
    """Branching coral or seaweed growing from (x, y) toward angle `a`; `tip` colours a bead on every end."""
    x2, y2 = x + long * cos(a), y - long * sin(a)
    out = line(f"M{x:.0f} {y:.0f} L{x2:.0f} {y2:.0f}", w, colour)
    if not depth:
        return out + (f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="{w * .62:.1f}" fill="{tip}"/>' if tip else "")
    return out + "".join(tree(x2, y2, a + k * split * (1 + .25 * ((depth * 5 + k) % 3 - 1)), long * shrink * (1 + .12 * k * (-1) ** depth), w * .8, depth - 1, colour, split, shrink, tip) for k in (-1, 1))


def ribbon(name, x, y, h, lean, w, colour, wave=14):
    """One wavy blade of seaweed, `h` tall."""
    p = [(x + lean * f + wave * sin(f * 9 + x), y - h * f, w * (.45 + 1.5 * f * (1 - f)) if f < 1 else 1.5) for f in (0, .17, .34, .5, .67, .84, 1)]
    return shaded(name, tube(*p), *fur(colour), line("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b, _ in p), max(w * .14, 1.6), mix(colour, "#1e120c", .25)))


def dome(name, colour, inside="", rx=130, ry=120, y=300):
    return shaded(name, f"M{224 - rx} {y} C{224 - rx * 1.12:.0f} {y - ry * 1.33:.0f} {224 + rx * 1.12:.0f} {y - ry * 1.33:.0f} {224 + rx} {y} Q224 {y + 16} {224 - rx} {y}Z", *fur(colour), inside)


def feelers(n, rx, y, h, w, colour, tip, spread=.7, x=224):
    return soft.crown(x, y, rx, n, h, colour, w, spread, 10, tip)


def plume(x, y, h, colour, w=5, barb=24):
    """Feathery fan of a tube worm."""
    return "".join(soft.frond([(x, y), (x + k * h * .22, y - h * .55), (x + k * h * .46, y - h * (.98 - .12 * abs(k)))], barb, colour if k % 2 else mix(colour, "#ffffff", .25), w * .7, 3) for k in (-2, 2, -1, 1, 0))


def lumps(rows, colour):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{mix(colour, "#1e120c", .22)}"/><circle cx="{x - r * .1:.1f}" cy="{y - r * .16:.1f}" r="{r * .86:.1f}" fill="{colour}"/><circle cx="{x - r * .25:.1f}" cy="{y - r * .4:.1f}" r="{r * .34:.1f}" fill="{mix(colour, "#ffffff", .35)}"/>' for x, y, r in rows)


def kelp(blade, stem, float_c, n, h=600, base=470):
    out, at_ = "", lambda f: (224 + 20 * sin(f * 8), base - h * f)
    stipe = line("M" + " L".join("{:.0f} {:.0f}".format(*at_(i / 24)) for i in range(25)), 8, stem)
    for i in range(n):
        x, y = at_((i + 1.6) / (n + 1.6))
        k = 1 if i % 2 else -1
        out += at(x, y, -24, mirror(f'<path d="M0 0 C24 -16 40 -8 56 -16 C74 -26 96 -10 118 -22 C102 6 70 14 46 14 C26 16 10 10 0 0Z" fill="{blade if i % 3 else mix(blade, "#1e120c", .16)}"/><path d="M6 0 C40 0 70 -2 104 -14" fill="none" stroke="{stem}" stroke-width="2.500"/>', f"{k} 1"), .95) + f'<ellipse cx="{x + k * 9:.0f}" cy="{y - 3:.0f}" rx="10" ry="7" fill="{float_c}"/>'
    return stipe + out


def rock(name, d, colour, marks=""):
    return shaded(name, d, *fur(colour), marks)


stake = lambda x: shaded(f"stk{x}", f"M{x - 7} 330 L{x - 6} 84 H{x + 6} L{x + 7} 330Z", *fur("#8a6844"), line(f"M{x - 1} 100 V320", 2, "#5f442a"))  # noqa: E731
bunch = lambda x, y, c, s=1: "".join(tree(x, y, -pi / 2 + k * .55, 24 * s, 9 * s, 3, c, .5, .78) for k in (-2, -1, 0, 1, 2))  # noqa: E731
bush = lambda c, tip: "".join(tree(224, 296, pi / 2 + k * .42, 54, 17, 3, c if k % 2 else mix(c, "#1e120c", .16), .42, .76, tip) for k in (-3, 3, -2, 2, -1, 1, 0))  # noqa: E731

DECOR = {
    # tropical reef
    "Staghorn coral": ("still", .8, "".join(tree(224 + k * 16, 300, pi / 2 + k * .3, 62, 19, 3, "#e8a45c" if k % 2 else "#d08a44", .4, .8, "#fff0d8") for k in (-3, 3, -2, 2, -1, 1, 0))),
    "Brain coral": ("still", 1, dome("br", "#7fb85c", "".join(line(f"M{84 + i % 2 * 10} {y} " + " ".join("q14 -16 28 0 t28 0" for _ in range(6)), 6, "#4f8a3c") for i, y in enumerate(range(172, 310, 19))))),
    "Table coral": ("still", 1.5, shaded("tb", "M190 300 C206 270 208 240 176 206 H272 C240 240 242 270 258 300Z", *fur("#6a7ac0")) + shaded("tt", "M50 188 C70 164 140 158 224 158 C308 158 378 164 398 188 C380 212 300 224 224 224 C148 224 68 212 50 188Z", *fur("#8a9ae0")) + lumps([(x, 164 - (x * 7 % 9), 13) for x in range(72, 384, 21)], "#a9b8f4")),
    "Cauliflower coral": ("still", .4, lumps([(120, 262, 34), (328, 262, 34), (156, 218, 36), (292, 218, 36), (224, 190, 40), (190, 250, 38), (258, 250, 38), (224, 226, 34), (140, 288, 26), (308, 288, 26), (224, 284, 36), (176, 180, 24), (272, 180, 24)], "#f07a9a")),
    "Fire coral": ("still", .5, "".join(shaded(f"fc{i}", f"M{x - 20} 300 C{x - 30} 240 {x - 40} 200 {x - 30} {t} C{x - 20} {t - 16} {x - 10} {t + 10} {x} {t - 6} C{x + 10} {t + 10} {x + 22} {t - 14} {x + 32} {t + 4} C{x + 38} 210 {x + 26} 250 {x + 20} 300Z", *fur("#d9a03c"), line(f"M{x - 26} {t + 6} q8 6 16 0 t16 0 t16 0", 9, "#fff2d0")) for i, (x, t) in enumerate(((130, 170), (318, 160), (224, 126), (180, 204), (268, 200))))),
    "Toadstool leather coral": ("sway", .6, shaded("tl", "M176 304 C196 260 196 220 184 188 H264 C252 220 252 260 272 304Z", *fur("#d9b48a")) + feelers(17, 128, 150, 38, 5, "#f0d8b4", "#fff6e4") + shaded("tc", "M72 164 C80 120 150 130 188 142 C214 128 236 128 262 142 C304 128 368 122 376 164 C366 204 300 208 224 208 C148 208 82 204 72 164Z", *fur("#e8c49a"), spots([(x, 162 + x * 5 % 28, 3) for x in range(96, 360, 17)], "#fff2dc"))),
    "Sea whip": ("sway", 1, "".join(line(f"M{224 + k * 9} 302 C{224 + k * 20} 230 {224 + k * 44} 170 {224 + k * 34} {70 + abs(k) * 26}", 11, "#e0482c" if k % 2 else "#f0663c") for k in (-3, 3, -2, 2, -1, 1, 0)) + shaded("sb", "M176 304 C184 284 264 284 272 304Z", *fur("#8a7a6a"))),
    "Magnificent anemone": ("wave", .6, feelers(15, 120, 188, 104, 17, "#e8d08a", "#f7ecc0", .5) + feelers(12, 100, 200, 78, 17, "#d9bc6a", "#fff4d0", .45) + shaded("ma", "M92 200 C120 184 328 184 356 200 C344 250 318 290 304 304 H144 C130 290 104 250 92 200Z", *fur("#8a4ac0"))),
    "Bubble-tip anemone": ("wave", .3, feelers(13, 100, 216, 84, 14, "#d9705a", "#f7b09a", .6).replace('r="10.1"', 'r="17"') + feelers(10, 80, 232, 60, 14, "#c85a48", "#ff9a8a", .55).replace('r="10.1"', 'r="17"') + dome("bt", "#a8463c", "", 96, 70)),
    "Christmas tree worms": ("open", .1, "".join(at(x, y, 0, "".join(f'<path d="M{-w} {t} Q0 {t + 16} {w} {t} Q0 {t - 20} {-w} {t}Z" fill="{c if i % 2 else mix(c, "#ffffff", .3)}"/>' for i, (w, t) in enumerate(((40, 0), (33, -20), (26, -40), (18, -59), (10, -76)))), s) for x, y, s, c in ((138, 212, .95, "#2f6fe0"), (206, 190, 1.05, "#e8402c"), (284, 194, .95, "#f2b81e"), (338, 238, .8, "#e07ad0"))) + dome("cw", "#c8a878", spots([(120 + i * 23 % 220, 214 + i * 37 % 80, 5) for i in range(26)], "#a88454"), 136, 96)),
    "Giant barrel sponge": ("still", 1.5, shaded("bs", "M140 304 C96 250 90 150 122 92 H326 C358 150 352 250 308 304Z", *fur("#a8503c"), "".join(line(f"M{x} 90 C{x + (x - 224) * .35:.0f} 160 {x + (x - 224) * .3:.0f} 240 {224 + (x - 224) * .8:.0f} 304", 6, "#7a3428") for x in range(136, 330, 22))) + '<ellipse cx="224" cy="93" rx="102" ry="22" fill="#c87058"/><ellipse cx="224" cy="95" rx="78" ry="14" fill="#4a1d18"/>'),
    "Halimeda": ("sway", .2, "".join(at(224 + sin(k * .3) * (14 + i * 25), 300 - cos(k * .3) * i * 25, k * 17, f'<ellipse rx="19" ry="15" fill="{"#6fb04a" if (i + k) % 2 else "#5a9a3c"}"/>') for k in (-4, 4, -3, 3, -2, 2, -1, 1, 0) for i in range(8 - abs(k) // 2))),
    # seaweed farm
    "Seaweed line": ("sway", 2, stake(70) + stake(378) + line("M70 110 Q224 140 378 110", 6, "#e8dcc0") + "".join(bunch(x, 126 - abs(x - 224) / 14, c) for x, c in ((108, "#6f9a3c"), (166, "#a8503c"), (224, "#6f9a3c"), (282, "#a8503c"), (340, "#6f9a3c")))),
    "Green eucheuma": ("sway", .4, bush("#7faa3c", "#b8d46a")),
    "Red eucheuma": ("sway", .4, bush("#a8483c", "#e08a6a")),
    "Sea grapes": ("sway", .15, "".join(line(f"M224 300 Q{224 + k * 30} 250 {224 + k * 36} {150 + abs(k) * 16}", 6, "#4f8a3c") + lumps([(round(224 + k * 36 * min(1, .35 + f * .7) + s * 13), round(284 - (134 - abs(k) * 16) * f), 12) for f in (.2, .36, .52, .68, .84, 1) for s in (-1, 1)], "#7fc04a") for k in (-3, 3, -1.500, 1.500, 0))),
    "Sea lettuce": ("sway", .3, "".join(shaded(f"sl{i}", f"M224 304 C{224 + k * 40} 270 {224 + k * 90} 250 {224 + k * 84} {t} Q{224 + k * 70} {t + 16} {224 + k * 58} {t - 14} Q{224 + k * 44} {t + 8} {224 + k * 30} {t - 26} Q{224 + k * 12} {t - 6} {224 - k * 10} {t - 14} C{224 - k * 16} 220 {224 - k * 8} 270 224 304Z", *fur(c)) for i, (k, t, c) in enumerate(((-1.500, 200, "#5fa83c"), (1.500, 196, "#5fa83c"), (-.9, 150, "#7fc850"), (1, 160, "#74bc48"), (.4, 190, "#94d864"))))),
    "Sargassum": ("sway", 1, "".join(line(f"M224 302 Q{224 + k * 34} 200 {224 + k * 46} {70 + abs(k) * 34}", 6, "#8a5f24") + "".join(at(224 + k * 46 * f ** .7, 302 - (232 - abs(k) * 34) * f, 30 * s, mirror('<path d="M0 0 C14 -12 32 -12 46 -4 C32 8 14 8 0 0Z" fill="#b8862c"/>', f"{s} 1")) + f'<circle cx="{224 + k * 46 * f ** .7 + s * 9:.0f}" cy="{302 - (232 - abs(k) * 34) * f + 9:.0f}" r="7" fill="#d9ac4a"/>' for i, f in enumerate((.25, .38, .5, .62, .74, .86, .98)) for s in ((-1) ** i,)) for k in (-2, 2, -1, 1, 0))),
    "Peacock's tail seaweed": ("sway", .12, "".join(at(x, y, r, shaded(f"pt{i}", "M0 60 C-50 20 -80 -20 -66 -50 C-30 -80 30 -80 66 -50 C80 -20 50 20 0 60Z", *fur("#b89a6a"), "".join(f'<path d="M-90 {q} C-40 {q - 38} 40 {q - 38} 90 {q}" fill="none" stroke="#f0e4c8" stroke-width="6"/>' for q in (-22, 0, 22, 44))), s) for i, (x, y, r, s) in enumerate(((140, 230, -24, .95), (310, 226, 22, .95), (224, 180, 0, 1.1), (186, 260, -10, .75), (268, 262, 12, .75))))),
    # kelp forest
    "Giant kelp": ("sway", 30, kelp("#a88a2c", "#7a5f1e", "#d9bc4a", 13)),
    "Bull kelp": ("sway", 18, line("M224 470 C200 340 250 200 224 20", 10, "#8a7a34") + "".join(ribbon(f"bk{i}", 224 + k * 4, -14, 1, 0, 1, "#8a7a34") + shaded(f"bl{i}", tube((224 + k * 6, -30, 5), (224 + k * 38, -90 + abs(k) * 10, 11), (224 + k * 66, -40 + abs(k) * 10, 12), (224 + k * 74, 60, 9), (224 + k * 70, 130, 2)), *fur("#a89a3c" if k % 2 else "#94862f")) for i, k in enumerate((-3, 3, -2, 2, -1, 1))) + shaded("bf", "M206 -10 C196 -50 252 -50 242 -10 C238 14 232 26 224 34 C216 26 210 14 206 -10Z", *fur("#b8a84a"))),
    "Sugar kelp": ("sway", 3, "".join(ribbon(f"sk{i}", 224 + k * 12, 304, h, k * 34, 26, c, 10) for i, (k, h, c) in enumerate(((-2, 230, "#8a6a24"), (2, 240, "#8a6a24"), (-1, 300, "#a8842c"), (1, 280, "#a8842c"), (0, 330, "#b8943c"))))),
    "Dulse": ("sway", .4, "".join(ribbon(f"du{i}", 224 + k * 9, 304, h, k * 42, 17, c, 8) for i, (k, h, c) in enumerate(((-3, 130, "#8a2434"), (3, 140, "#8a2434"), (-2, 180, "#a83044"), (2, 176, "#a83044"), (-1, 214, "#b83a50"), (1, 204, "#b83a50"), (0, 230, "#c84a60"))))),
    "Feather duster worm": ("open", .2, line("M224 304 C214 260 236 230 224 190", 17, "#b8a484") + plume(224, 196, 128, "#c8503c", 6, 30)),
    "Plumose anemone": ("wave", .3, "".join(line(f"M{224 + k * 8:.0f} 142 q{k * 5:.0f} -30 {k * 9:.0f} {-54 + abs(k) * 4:.0f}", 7, "#fff6ec" if k % 2 else "#f7dcc8") for k in range(-10, 11)) + shaded("pa", "M176 304 C196 270 190 210 180 172 C130 160 130 124 160 122 C190 140 258 140 288 122 C318 124 318 160 268 172 C258 210 252 270 272 304Z", *fur("#f2d4bc"))),
    "Dead man's fingers": ("sway", .2, "".join(shaded(f"df{i}", tube((224 + k * 14, 300, 20), (224 + k * 34, 230, 23), (224 + k * 46, t, 18)), *fur(c), spots([(round(224 + k * 34 + (j * 13 % 30 - 15)), 176 + j * 11, 2.6) for j in range(11)], "#ffffff")) for i, (k, t, c) in enumerate(((-2, 190, "#f0b88a"), (2, 184, "#f0b88a"), (-.9, 140, "#f7c89c"), (1, 150, "#f7c89c"), (0, 120, "#fbd4ac"))))),
    # mangrove
    "Turtle grass": ("sway", .4, "".join(ribbon(f"tg{i}", 224 + k * 13, 304, 150 + (i * 47) % 90, k * 9, 8, "#4f9a3c" if i % 2 else "#6fb44a", 6) for i, k in enumerate((-6, 6, -5, 5, -4, 4, -3, 3, -2, 2, -1, 1, 0)))),
    "Mangrove roots": ("still", 3, "".join(line(f"M224 {60 + abs(k) * 16} C{224 + k * 40} {90 + abs(k) * 10} {224 + k * 52} 200 {224 + k * 54} 304", 17 - abs(k) * 2, "#7a5a40" if k % 2 else "#8f6c4e") for k in (-3, 3, -2, 2, -1, 1)) + shaded("mr", "M200 304 C206 200 200 100 196 -20 H252 C248 100 242 200 248 304Z", *fur("#8f6c4e"), line("M216 0 V280 M232 -10 V290", 3, "#6b4c34")) + "".join(at(x, y, r, '<path d="M0 0 C30 -30 70 -30 96 -4 C70 18 30 20 0 0Z" fill="#4f9a48"/>', s) for x, y, r, s in ((210, -10, 200, 1), (238, -10, -20, 1), (212, -14, 235, .95), (236, -14, -55, .95), (224, -16, -90, 1), (206, 0, 170, .8), (242, 0, 10, .8)))),
    "Mangrove seedling": ("sway", .6, line("M224 304 C220 250 228 200 224 130", 13, "#7f9a4a") + "".join(line(f"M224 {290 - abs(k) * 8} Q{224 + k * 18} 284 {224 + k * 22} 306", 6, "#8a6844") for k in (-2, -1, 1, 2)) + "".join(at(224, y, r, '<path d="M0 0 C22 -30 60 -34 88 -6 C62 18 24 18 0 0Z" fill="#5fae50"/><path d="M6 0 L78 -6" stroke="#3f8038" stroke-width="3"/>', s) for y, r, s in ((136, -24, 1), (136, 204, 1), (128, -62, .85), (128, 242, .85)))),
    # icy sea and deep ocean
    "Volcano sponge": ("still", 1.5, shaded("vs", "M112 304 C150 250 164 170 164 110 H284 C284 170 298 250 336 304Z", *fur("#f0ead4"), "".join(line(f"M{x} 120 L{224 + (x - 224) * 1.7:.0f} 300", 4, "#cfc6a4") for x in range(178, 280, 15))) + '<ellipse cx="224" cy="110" rx="60" ry="15" fill="#fbf8ea"/><ellipse cx="224" cy="111" rx="42" ry="9" fill="#6f6648"/>'),
    "Antarctic soft coral": ("sway", .5, "".join(tree(224 + k * 8, 302, pi / 2 + k * .34, 66, 20, 3, "#f0a0b4" if k % 2 else "#e08aa4", .5, .74, "#fff0f4") for k in (-2, 2, -1, 1, 0))),
    "Giant tube worms": ("open", 2, "".join(shaded(f"gt{i}", tube((224 + k * 26, 306, 13), (224 + k * 36, 220, 14), (224 + k * 40, t, 15)), *fur("#f4f0e4"), "".join(line(f"M{180 + k * 40:.0f} {y} h90", 2.4, "#cfc8b4") for y in range(t + 10, 300, 22))) + shaded(f"gp{i}", tube((224 + k * 40, t + 4, 8), (224 + k * 42, t - 28, 15), (224 + k * 44, t - 62, 9)), *fur("#e0302c"), line(f"M{224 + k * 41} {t} V{t - 60}", 2.6, "#a81c1c")) for i, (k, t) in enumerate(((-3, 190), (3, 180), (-1.500, 140), (1.500, 150), (-2.300, 220), (2.300, 226), (0, 116), (.8, 210), (-.8, 220))))),
    "Black smoker": ("smoke", 6, shaded("sm", "M112 306 C140 280 150 240 166 214 C160 180 178 150 184 110 H232 C236 150 250 170 252 196 C262 176 270 166 274 150 H304 C308 180 316 200 306 226 C318 260 330 284 344 306Z", *fur("#6b5f5a"), spots([(180, 180, 7), (210, 230, 9), (170, 270, 8), (250, 260, 9), (290, 210, 6), (226, 160, 6), (300, 270, 7)], "#c88a4c") + spots([(200, 140, 5), (240, 220, 6), (196, 290, 7), (280, 250, 6)], "#e8c46a")) + '<ellipse cx="208" cy="110" rx="24" ry="7" fill="#231d1c"/><ellipse cx="289" cy="150" rx="15" ry="5" fill="#231d1c"/>'),
    "Bamboo coral": ("sway", 1.5, "".join(tree(224, 304, pi / 2 + k * .3, 78, 9, 3, "#e8dcc8" if k else "#f7efe0", .34, .82, "#f0a878") for k in (-1, 1, 0)) + shaded("bb", "M192 306 C200 288 248 288 256 306Z", *fur("#8a7f74"))),
    "Bubblegum coral": ("sway", 2.5, "".join(tree(224 + k * 8, 304, pi / 2 + k * .36, 70, 20, 3, "#e85a7a" if k % 2 else "#d9466a", .4, .8, "#ff9ab4") for k in (-2, 2, -1, 1, 0))),
    "Black coral": ("sway", 2, "".join(soft.frond([(224, 304), (224 + k * 40, 210), (224 + k * 66, 90 + abs(k) * 26)], 40, "#4a3a34" if k % 2 else "#5f4a40", 7, 3) for k in (-2, 2, -1, 1, 0))),
    "Sea pen": ("sway", .5, soft.frond([(224, 210), (228, 140), (222, 40)], 76, "#f08a4c", 13, 3, .7) + shaded("sp", tube((224, 306, 14), (222, 260, 18), (226, 206, 11)), *fur("#f7b48a"))),
    # fresh water
    "River stones": ("still", .5, "".join(shaded(f"rs{i}", f"M{x - w} {y} C{x - w} {y - h * 1.3:.0f} {x + w} {y - h * 1.3:.0f} {x + w} {y} Q{x} {y + 12} {x - w} {y}Z", *fur(c)) for i, (x, y, w, h, c) in enumerate(((160, 290, 74, 80, "#8a8f94"), (292, 292, 84, 64, "#a39a8a"), (232, 304, 66, 44, "#6f7a80"), (110, 304, 40, 26, "#b0a898"), (354, 306, 36, 24, "#7f8a8c"))))),
    "Willow moss": ("sway", .4, "".join(soft.frond([(224 + k * 14, 304), (224 + k * 40, 250 - abs(k) * 4), (224 + k * 70, 196 + abs(k) * 12)], 17, "#3f7a3c" if k % 2 else "#5f9a4a", 6, 3) for k in (-3, 3, -2, 2, -1, 1, 0))),
    "Water crowfoot": ("sway", .8, "".join(ribbon(f"wc{i}", 224 + k * 12, 304, h, k * 40, 7, "#5a9a4c" if k % 2 else "#4a8440", 12) + "".join(f'<circle cx="{224 + k * 52 + 12 * cos(a):.0f}" cy="{296 - h + 12 * sin(a):.0f}" r="8" fill="#fff"/>' for a in (0, 1.257, 2.513, 3.77, 5.027)) + f'<circle cx="{224 + k * 52}" cy="{296 - h}" r="6" fill="#f7cf3c"/>' for i, (k, h) in enumerate(((-3, 150), (3, 160), (-2, 200), (2, 190), (-1, 224), (1, 230), (0, 250))))),
    "Driftwood": ("still", 1.2, line("M196 250 C170 200 120 190 96 130 M150 200 C140 160 160 130 150 96 M262 240 C290 200 330 190 350 140 M310 196 C320 160 300 130 316 100", 17, "#6a4c34") + shaded("dw", "M40 304 C70 262 140 250 200 236 C250 224 330 236 410 296 C400 312 60 316 40 304Z", *fur("#7a5a3e"), line("M90 290 C160 262 240 262 330 284 M130 300 C200 284 280 284 360 300", 4, "#553b28"))),
    "River limpets": ("still", .1, rock("rl", "M84 306 C76 250 120 206 176 200 C210 170 280 180 306 220 C354 230 376 262 366 306Z", "#8f9698") + "".join(shaded(f"lm{i}", f"M{x - 26} {y} Q{x - 8} {y - 34} {x + 4} {y - 34} Q{x + 20} {y - 20} {x + 26} {y} Q{x} {y + 10} {x - 26} {y}Z", *fur("#5a4c3c")) for i, (x, y) in enumerate(((160, 250), (232, 222), (292, 262), (220, 282))))),
    "Tape grass": ("sway", .7, "".join(ribbon(f"va{i}", 224 + k * 10, 304, 210 + (i * 53) % 90, k * 12, 7, "#6fae4c" if i % 2 else "#558f3c", 9) for i, k in enumerate((-5, 5, -4, 4, -3, 3, -2, 2, -1, 1, 0)))),
    "Amazon sword": ("sway", .4, "".join(at(224, 302, k * 17 - 90, shaded(f"as{i}", f"M0 0 L60 -4 C90 -30 150 -30 {n} 0 C150 30 90 30 60 4Z", *fur("#5fa844" if i % 2 else "#4a8c38"), line(f"M0 0 H{n - 12}", 3, "#35692a"))) for i, (k, n) in enumerate(((-4, 150), (4, 150), (-3, 180), (3, 176), (-2, 206), (2, 210), (-1, 226), (1, 230), (0, 240))))),
    "Java fern": ("sway", .25, "".join(at(224, 290, k * 20 - 90, shaded(f"jf{i}", f"M0 -5 C40 -22 120 -22 {n} 0 C120 22 40 22 0 5Z", *fur("#3f7f3c" if i % 2 else "#4f9548"), line(f"M4 0 H{n - 10}", 4, "#275a2a") + line(" ".join(f"M{x} 0 l12 -16 M{x} 0 l12 16" for x in range(24, n - 24, 20)), 2.4, "#2f6a30"))) for i, (k, n) in enumerate(((-3, 150), (3, 146), (-2, 184), (2, 180), (-1, 204), (1, 208), (0, 216)))) + shaded("jr", "M150 306 C160 278 290 278 300 306Z", *fur("#7a5a3e"))),
    "Hornwort": ("sway", .6, "".join("".join(line(" ".join(f"M{224 + k * (12 + 42 * f):.0f} {300 - h * f:.0f} l{s * 21 * (1.1 - f * .5):.0f} -13" for s in (-1, 1)), 4, "#5f9f4a" if j % 2 else "#4a8440") for j, f in enumerate(i / 16 for i in range(1, 17))) + line(f"M{224 + k * 12} 304 L{224 + k * 54} {300 - h}", 5, "#3f7038") for k, h in ((-2, 190), (2, 200), (-1, 240), (1, 232), (0, 262)))),
    "Water lily": ("sway", 1, "".join(line(f"M{224 + (x - 224) * .15:.0f} 304 Q{224 + (x - 224) * .3:.0f} {y + 90} {x} {y}", 6, "#6a8a4a") for x, y in ((110, 112), (330, 128), (224, 70), (176, 150))) + "".join(shaded(f"lp{i}", f"M{x - 70} {y} C{x - 64} {y - 22} {x + 64} {y - 22} {x + 70} {y} C{x + 60} {y + 18} {x - 60} {y + 18} {x - 70} {y}Z", *fur("#5fa850"), line(f"M{x - 56} {y} H{x + 56}", 3, "#3f7f38")) for i, (x, y) in enumerate(((110, 112), (330, 128), (176, 152)))) + "".join(at(224, 74, r, f'<path d="M0 0 C-18 -26 -12 -54 0 -66 C12 -54 18 -26 0 0Z" fill="{c}"/>') for r, c in ((-78, "#f7a8c8"), (78, "#f7a8c8"), (-52, "#fbc0d8"), (52, "#fbc0d8"), (-26, "#fdd6e6"), (26, "#fdd6e6"), (0, "#ffe8f2"))) + '<circle cx="224" cy="68" r="11" fill="#f7cf3c"/>'),
    "Sacred lotus": ("sway", 1.5, "".join(line(f"M{224 + (x - 224) * .2:.0f} 304 Q{224 + (x - 224) * .5:.0f} 200 {x} {y}", 8, "#6a8f4a") for x, y in ((112, 130), (340, 150), (230, 60))) + "".join(shaded(f"ll{i}", f"M{x - 74} {y - 12} C{x - 40} {y + 30} {x + 40} {y + 30} {x + 74} {y - 12} C{x + 40} {y - 30} {x - 40} {y - 30} {x - 74} {y - 12}Z", *fur("#6fb08a"), line(f"M{x} {y + 14} L{x - 50} {y - 14} M{x} {y + 14} L{x} {y - 22} M{x} {y + 14} L{x + 50} {y - 14}", 3, "#4a8564")) for i, (x, y) in enumerate(((112, 130), (340, 150)))) + "".join(at(230, 66, r, f'<path d="M0 0 C-24 -28 -16 -66 0 -82 C16 -66 24 -28 0 0Z" fill="{c}"/>') for r, c in ((-66, "#f08ab0"), (66, "#f08ab0"), (-40, "#f7a0c0"), (40, "#f7a0c0"), (-18, "#fbb8d2"), (18, "#fbb8d2"), (0, "#ffd0e2")))),
    "Giant water lily": ("sway", 3, line("M224 304 C210 220 236 160 224 96", 13, "#7a6a3c") + "".join(line(f"M{224 + k * 6} 304 Q{224 + k * 40} 250 {224 + k * 46} 210", 7, "#7a6a3c") for k in (-1, 1)) + shaded("gw", "M50 74 L58 100 C110 126 338 126 390 100 L398 74 C338 92 110 92 50 74Z", *fur("#a8583c")) + '<ellipse cx="224" cy="76" rx="174" ry="24" fill="#6fae4a"/>' + line("M224 76 L70 72 M224 76 L378 72 M224 76 L140 94 M224 76 L308 94 M224 76 L140 58 M224 76 L308 58", 3, "#4a8438")),
    "Golden apple snail": ("creep", .06, snail(shaded("ga", "M120 214 C110 130 180 84 250 100 C320 116 340 190 300 222 C250 240 150 240 120 214Z", *fur("#e0a83c"), line("M150 214 C140 150 200 112 246 128 C290 146 290 200 250 206 C214 206 204 170 232 162", 7, "#a8742c") + line("M128 180 C140 130 190 100 240 104", 5, "#c08a30")), "#b89a6a")),
    # everywhere
    "Rock": ("still", .8, rock("rk", "M84 306 C76 250 120 196 176 190 C210 160 280 170 306 210 C354 220 376 262 366 306Z", "#8a9bb0", line("M176 192 C190 220 180 250 200 276 M306 212 C290 236 300 250 292 270", 4, "#66768a"))),
    "Mossy rock": ("still", .5, rock("rm", "M110 306 C96 240 150 170 220 172 C300 170 352 240 338 306Z", "#7a7f78", '<path d="M90 236 C130 226 150 250 180 230 C210 214 240 248 270 226 C300 216 330 240 360 226 V150 H90Z" fill="#6f9a4a"/>')),
}
