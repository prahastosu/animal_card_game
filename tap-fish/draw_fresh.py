"""Freshwater animals drawn for the game, with tools for trout, catfish, newts, crocodiles, frogs, otters and water insects. FRESH has the same form as SEA in draw_sea.py."""
from draw_sea import *  # noqa: F403
from draw_sea import RAY_SPOTS, wavy
from draw_more import FLANK, grid, penguin, wash
from draw import BEAK, DISC, INKY, OVAL, SLIM

TROUT = [(76, 170, 12), (130, 170, 21), (200, 169, 34), (275, 169, 39), (335, 170, 31), (372, 171, 21), (394, 174, 9)]
CARP = [(88, 170, 14), (136, 170, 26), (200, 168, 44), (268, 168, 49), (326, 171, 40), (366, 174, 25), (392, 178, 10)]
CATTY = [(60, 172, 9), (116, 172, 19), (186, 171, 31), (256, 171, 39), (318, 173, 38), (362, 176, 29), (392, 180, 15)]
WALK4 = [(14, 176, 4), (74, 170, 12), (140, 168, 20), (206, 168, 28), (270, 167, 28), (322, 165, 23), (362, 165, 25), (392, 169, 14)]
TINY = [(84, 170, 9), (130, 170, 18), (196, 169, 32), (266, 169, 38), (326, 170, 32), (366, 171, 21), (390, 173, 9)]


def trout(skin, belly="#f2ead8", marks="", p=None, fins=None, tail=(50, 46, .72), d1=(236, 34, 40, 14), anal=(142, 26, 26, 14), eye=(362, 162, 6), iris="#e8c66a", adipose=True, over="", mouth=None):
    """Trout and salmon: one back fin and the small extra fin in front of the tail."""
    return swift(skin, belly, p or TROUT, tail, d1, (134, 15, 11, 12) if adipose else None, anal, fins=fins, marks=marks, eye=eye, iris=iris, pect=(306, 184, 44, 20), low=.8, deep=.7, over=over, mouth=mouth or "M396 180 q-16 6 -34 2")


def whiskers(rows, colour, w=3.4):
    return line(" ".join(f"M{x} {y} q{dx * .5:.0f} {dy * .2:.0f} {dx} {dy}" for x, y, dx, dy in rows), w, colour)


def cat(skin, belly="#ece6d4", marks="", p=None, tail=(50, 44, .5), d1=(250, 40, 30, 14), adipose=(128, 14, 26, 14), anal=None, fins=None, beard=None, eye=(356, 158, 4.5), iris="#e8d8a0", over="", w=3.6):
    """Catfish: broad flat head with whiskers."""
    p, t, f = p or CATTY, fur(skin), fur(fins or skin)
    x, y, _ = p[0]
    beard = beard or [(388, 172, 62, -22), (386, 184, 52, 26), (374, 192, 26, 34), (362, 196, 12, 34)]
    return (caudal("t", x + 6, y, 0, tail[0], tail[1], tail[1], tail[2], f, 4) + "".join(fin(n, a[0], side(p, a[0]) + 5, 0, a[2], a[1], a[3], f) for n, a in (("d1", d1), ("d2", adipose)) if a)
            + edge("a", p, *(anal or (10, 24, 20)), f, -1, .5, 4) + fan("pv", 216, side(p, 216, 1) - 8, 124, 36, 22, f, 3) + trunk("body", p, t, belly, marks, low=.75, deep=.65)
            + fan("p", 306, side(p, 306, 1) - 14, 142, 54, 30, f, 4) + whiskers(beard, mix(skin, "#1e120c", .4), w) + line(f"M{p[-1][0] + 4} {p[-1][1] + 5} q-18 9 -40 4", 3.2, mix(skin, "#1e120c", .55)) + look(*eye, iris, INKY) + over)


def newt(skin, belly=None, marks="", p=None, sail=None, legs_=16, eye=(368, 154, 5), iris="#d9a83c", over="", w=11):
    """Salamander swimming, legs held back; `sail` colours the fin on the tail and back."""
    p, t, d = p or WALK4, fur(skin), far(fur(skin))
    s = fur(sail or mix(skin, "#1e120c", .12))
    leg = lambda n, x, c: limb(n, [(x, side(p, x, 1) - 10), (x - 30, side(p, x, 1) + legs_ - 6), (x - 66, side(p, x, 1) + legs_ - 4)], w, c, 4, 178)  # noqa: E731
    return (edge("tu", p, 1, 30, 17, s, 1, .3, 0) + edge("td", p, 1, 22, 15, s, -1, .3, 0) + leg("a2", 318, d) + leg("b2", 206, d) + trunk("body", p, t, belly, marks) + leg("a1", 298, t) + leg("b1", 186, t)
            + line(f"M{p[-1][0] + 8} {p[-1][1] + 4} q-24 10 -50 3", 3, mix(skin, "#1e120c", .5)) + look(*eye, iris, INKY) + over)


def croc(skin, belly, snout, marks="", eye=(352, 146, 6), lift=0):
    """Crocodile; `snout` = (length, thickness)."""
    n, k = snout
    p, t = [(-40, 176, 3), (30, 170, 11), (100, 170, 21), (176, 168, 32), (248, 168, 34), (306, 168, 27), (346, 165, 23), (384, 172, k + 3), (384 + n, 176, k)], fur(skin)
    leg = lambda m, x, c: limb(m, [(x, 188), (x - 32, 208), (x - 70, 212)], 13, c, 4, 176)  # noqa: E731
    teeth = "".join(f'<path d="M{x} {174 + (x - 384) * .03:.0f} l4 8 l4 -8Z" fill="#fbf8ea"/>' for x in range(372, 380 + n, 13))
    return (leg("a2", 292, far(t)) + leg("b2", 172, far(t)) + scutes(p, 6, 56, 3, 9, 7, mix(skin, "#1e120c", .35)) + trunk("body", p, t, belly, marks) + leg("a1", 270, t) + leg("b1", 150, t)
            + line(f"M{384 + n} 177 L372 176 q-16 4 -26 -2", 3, mix(skin, "#1e120c", .55)) + teeth + f'<circle cx="{eye[0]}" cy="{eye[1]}" r="11" fill="{t[1]}"/>' + look(*eye, "#e8c84c", INKY, True))


def frog(skin, marks="", leg=None, eye_="#d9a83c", w=1.0, web=None, belly_w=58, long=1.0, bulge=11, claws=False):
    """Frog from above, legs kicked back."""
    s, l_ = fur(skin), fur(leg or skin)
    x = -196 * long
    hind = shaded("web", f"M{x + 8:.0f} -58 L{x - 46:.0f} -92 L{x - 40:.0f} -68 L{x - 58:.0f} -58 L{x - 40:.0f} -46 L{x - 44:.0f} -26 L{x + 8:.0f} -44Z", *fur(web or mix(leg or skin, "#1e120c", .16))) + shaded("hl", tube((-44, -20, 20 * w), (-98, -58, 17 * w), (-146, -34, 11 * w), (x + 4, -52, 6 * w)), *l_)
    if claws:
        hind += line(f"M{x - 46:.0f} -92 l-9 -5 M{x - 58:.0f} -58 l-10 0 M{x - 44:.0f} -26 l-9 5", 5, "#1d1a18")
    front = shaded("fl", tube((48, -34, 12 * w), (62, -76, 9 * w), (96, -90, 5 * w)), *l_) + line("M94 -90 l18 -12 M96 -90 l22 0 M94 -88 l16 12", 5, mix(leg or skin, "#1e120c", .16))
    return above(hind + front + shaded("bd", f"M110 60 V0 C106 -34 74 {-belly_w * .9:.0f} 24 {-belly_w} C-24 {-belly_w - 2} -62 -40 -78 0 V60Z", *s, marks)) + "".join(f'<circle cx="294" cy="{170 + q * 30}" r="{bulge + 3}" fill="{s[1]}"/>' + look(296, 170 + q * 31, bulge * .75, eye_, INKY) for q in (-1, 1))


def otter(skin, belly, marks="", p=None, tail=None, nose="#2a2422", foot=None, over="", eye=(362, 150, 6), ear=(330, 134)):
    """Otter, beaver or shrew swimming, feet trailing; `tail` replaces the thin tail."""
    p = p or [(-16, 178, 4), (54, 174, 11), (124, 171, 22), (192, 169, 35), (258, 168, 37), (314, 162, 30), (352, 157, 29), (386, 163, 17)]
    t, f = fur(skin), fur(foot or skin)
    leg = lambda n, x, c: limb(n, [(x, side(p, x, 1) - 12), (x - 32, side(p, x, 1) + 8), (x - 72, side(p, x, 1) + 10)], 13, c, 4, 176)  # noqa: E731
    x, y, r = p[-1]
    return ((tail or "") + leg("a2", 306, far(f)) + leg("b2", 178, far(f)) + trunk("body", p, t, belly, marks, low=.9, deep=.55) + leg("a1", 286, f) + leg("b1", 156, f)
            + f'<ellipse cx="{ear[0]}" cy="{ear[1]}" rx="9" ry="8" fill="{t[2]}"/><ellipse cx="{ear[0] + 1}" cy="{ear[1] + 1}" rx="5" ry="4" fill="{mix(skin, "#1e120c", .5)}"/>' + line(f"M{x + 10} {y + 8} q-14 9 -30 3", 3, mix(skin, "#1e120c", .55))
            + line(f"M{x} {y + 2} l28 -5 M{x} {y + 5} l29 3 M{x - 2} {y + 8} l25 10", 1.8, "#fff6e8") + f'<ellipse cx="{x + 13}" cy="{y - 6}" rx="8" ry="6" fill="{nose}"/>' + look(*eye, "#2a2422", INKY) + over)


def nymph(skin, p, tails, legs_c=None, marks="", eyes=16, wing=True):
    """Young water insect from above, head to the right."""
    c = legs_c or mix(skin, "#1e120c", .2)
    legs_ = "".join(line(f"M{x} -10 L{x + a} -58 L{x + b} -96", 8, c) for x, a, b in ((74, 18, 44), (46, 2, 6), (18, -14, -40)))
    pads = shaded("wp", "M44 -10 C30 -44 -8 -42 -34 -22 C-30 -8 0 0 44 0Z", *fur(mix(skin, "#1e120c", .15))) if wing else ""
    x, _, r = p[0]
    out = "".join(line(f"M{x + 230} 170 Q{x + 200} {170 + k * 14} {x + 230 - n} {170 + k * h}", w, c) for k, n, h, w in tails)
    return out + above(legs_ + shaded("bd", tube(*p), *fur(skin), marks) + pads) + "".join(f'<circle cx="{230 + p[-1][0] - 6}" cy="{170 + q * eyes}" r="9" fill="#1d1a18"/><circle cx="{233 + p[-1][0] - 6}" cy="{168 + q * eyes}" r="3" fill="#fff"/>' for q in (-1, 1))


rings_on = lambda pts, r, out, inn: "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{out}"/><circle cx="{x}" cy="{y}" r="{r * .55:.1f}" fill="{inn}"/>' for x, y in pts)  # noqa: E731
SIDE_ = [(118, 160), (142, 176), (166, 154), (190, 178), (214, 150), (238, 174), (262, 146), (286, 172), (310, 152), (206, 164), (254, 160), (300, 162)]
TOP_ = [(120, 156), (144, 154), (166, 146), (184, 154), (202, 142), (220, 152), (240, 138), (258, 150), (280, 138), (298, 150), (318, 146), (336, 156), (152, 166), (194, 166), (230, 164), (270, 162), (310, 164)]
SCULPIN = [(80, 176, 8), (124, 175, 15), (186, 174, 25), (250, 172, 34), (312, 172, 41), (358, 176, 35), (388, 182, 20)]
LOACH = [(60, 172, 9), (116, 171, 14), (186, 170, 20), (256, 170, 23), (322, 171, 22), (366, 173, 17), (392, 177, 9)]

AROWANA = [(74, 172, 12), (124, 172, 24), (194, 173, 38), (264, 173, 41), (326, 171, 36), (370, 166, 24), (402, 156, 9)]
STUBBY = [(104, 170, 15), (146, 170, 36), (200, 168, 58), (258, 168, 61), (316, 170, 45), (360, 173, 27), (388, 177, 10)]
PYTHON = [(16, 146, 5), (46, 158, 14), (84, 173, 17), (136, 192, 20), (200, 176, 21), (262, 154, 21), (318, 160, 18), (358, 170, 13), (396, 171, 12)]
ANACONDA = [(14, 146, 7), (46, 158, 18), (84, 172, 23), (136, 190, 27), (200, 176, 29), (262, 154, 28), (318, 160, 23), (358, 170, 16), (398, 172, 14)]
SCALES = lambda c: "".join(line(f"M{x} {y} q12 14 0 28", 3, c) for x in range(104, 330, 26) for y in (140, 168))  # noqa: E731
ARO_MOUTH = lambda c: line("M404 152 Q388 176 364 188", 3.6, c) + whiskers([(404, 162, 26, -22), (402, 166, 28, -12)], c, 3.4)  # noqa: E731


def snakehead(skin, belly, marks, p=None, tail=(44, 32, 1.1), fins=None, d=(8, 42, 24), a=(8, 28, 20)):
    p = p or [(70, 170, 13), (124, 170, 23), (194, 169, 32), (264, 169, 35), (326, 170, 31), (374, 172, 23), (406, 175, 11)]
    return reef(skin, p, tail, fins, belly=belly, marks=marks, d=d, a=a, pect=(308, 188, 46, 30), eye=(374, 160, 6), over=line("M414 176 Q392 186 362 182", 3.4, mix(skin, "#1e120c", .55)))


def feather(skin, marks, p=None, back_=14, eye=(368, 164, 6), hump=1.0):
    """Knifefish: one long fin under the body and hardly any tail."""
    p, t = p or [(20, 178, 4), (70, 175, 13), (134, 171, 30), (206, 164, 48 * hump), (274, 164, 46 * hump), (332, 168, 30), (376, 172, 17), (400, 175, 8)], fur(skin)
    return edge("a", p, 1, 34, 24, far(t), -1, .3, 8) + fin("d", 220, side(p, 220) + 5, 0, 18, back_ * 2, 12, t) + trunk("body", p, t, None, marks) + fan("p", 314, 184, 160, 40, 18, far(t), 3) + line(f"M{p[-1][0] + 4} 178 q-14 9 -32 5", 3, mix(skin, "#1e120c", .55)) + look(*eye, "#e8d8a0", INKY)


ROUND = [(112, 170, 13), (146, 170, 40), (194, 170, 66), (250, 170, 72), (306, 169, 60), (350, 167, 41), (386, 170, 18)]

FRESH = {
    # ---- highland stream ----
    "Rainbow trout": ("fish", .6, trout("#7f9478", "#eef0ea", wash("M60 160 C160 166 280 160 410 160 V182 C280 184 160 184 60 178Z", "#e88a94") + grid(TOP_, 3, "#2c342c"))),
    "Brown trout": ("fish", .5, trout("#a8843c", "#f2dca4", grid(TOP_[::2], 4, "#4a3018") + rings_on(SIDE_[1::2], 7, "#f6e2b0", "#d9402c"), fins="#8f6a30")),
    "Brook trout": ("fish", .35, trout("#4f6a4c", "#f08a4c", spots([(x, y, 4) for x, y in SIDE_], "#e8dc8a") + line("M130 146 q8 8 16 0 t16 0 M190 140 q8 8 16 0 t16 0 M250 138 q8 8 16 0 t16 0", 4, "#c8c470"), fins="#e0643c")),
    "Golden trout": ("fish", .25, trout("#f0b83c", "#f0643c", "".join(f'<ellipse cx="{x}" cy="168" rx="9" ry="17" fill="#8a8a5c"/>' for x in range(120, 340, 27)) + line("M80 170 H360", 6, "#e8503c") + grid(TOP_[:4], 3.4, "#3a3020"), fins="#e88a2c")),
    "Cutthroat trout": ("fish", .4, trout("#b89a5a", "#f4e2b4", grid(TOP_ + SIDE_, 3, "#33302a"), over=line("M366 192 L334 200", 8, "#e8382c"))),
    "Bull trout": ("fish", .6, trout("#7a806a", "#f0ece0", spots([(x, y, 4.4) for x, y in SIDE_], "#f0c46a") + grid(TOP_[1::3], 3.6, "#f08a5c"), [(70, 170, 11), (126, 170, 19), (200, 169, 32), (275, 169, 37), (335, 170, 33), (376, 171, 25), (402, 175, 11)])),
    "Marble trout": ("fish", .6, trout("#9a9a6c", "#eee8d0", line(" ".join(f"M{x} {y} q8 -12 16 0 q8 10 18 -2" for x, y in ((104, 166), (146, 158), (150, 176), (190, 148), (196, 170), (236, 158), (240, 178), (276, 146), (284, 168), (322, 156))), 6, "#5a5a3c"))),
    "Cherry salmon": ("fish", .45, trout("#8fa0a0", "#f4f0ea", "".join(f'<ellipse cx="{x}" cy="168" rx="9" ry="19" fill="#5a6f78"/>' for x in range(116, 340, 30)) + grid(TOP_[::2], 3, "#33403f") + spots([(x, 176, 3) for x in range(130, 330, 28)], "#e8503c"))),
    "European grayling": ("fish", .4, edge("sail", TROUT, 18, 38, lambda t: 40 + 26 * (1 - t), fur("#8a5a7a"), 1, .5, 5) + trout("#a3a898", "#f0eee2", grid(TOP_[10:], 3, "#2f322c"), d1=None, fins="#8a7f8a")),  # its back fin is a tall sail
    "Huchen": ("fish", 1.1, trout("#a8705a", "#f0e0d0", grid(TOP_ + SIDE_[::3], 3.4, "#3a2620"), [(40, 170, 10), (104, 170, 17), (186, 169, 27), (268, 169, 31), (336, 170, 27), (384, 171, 20), (416, 174, 9)], eye=(380, 162, 5), d1=(226, 30, 34, 14), mouth="M416 180 q-20 6 -44 3")),
    "Sockeye salmon": ("fish", .65, trout("#d8382c", "#e0644c", wash("M338 90 C330 140 332 200 342 260 H440 V90Z", "#5f7a48"), [(76, 170, 12), (130, 170, 23), (194, 166, 44), (262, 163, 54), (326, 168, 38), (374, 171, 24), (402, 178, 10)], fins="#b82c24", eye=(366, 160, 6), mouth="M404 186 q-6 -10 -18 -8 q-14 6 -28 6")),
    "Mountain whitefish": ("fish", .35, trout("#a8a48a", "#f4f2e8", "", [(80, 170, 10), (130, 170, 18), (200, 169, 31), (275, 169, 36), (335, 170, 28), (374, 172, 16), (396, 176, 6)], tail=(56, 52, .4), mouth="M396 182 q-8 4 -16 2")),
    "European bullhead": ("walk", .1, reef("#8a7458", SCULPIN, (40, 26, 1.05), "#a08c6c", marks="".join(bar(x, 16, "#5a4632", 6) for x in (110, 160, 214, 268)) + grid(SIDE_, 3, "#5a4632"), d=(8, 40, 22), a=(8, 26, 14), pect=(306, 196, 58, 54), eye=(350, 146, 8), iris="#d9b85c", belly="#d8c8a4", over=line("M400 188 q-20 12 -46 4", 3.6, "#4a3826"))),
    "Stone loach": ("eel", .12, cat("#a8905c", "#eee2c0", grid(SIDE_ + TOP_[::2], 6, "#6d5832"), LOACH, (40, 26, .95), (226, 28, 24, 6), None, (12, 20, 14), beard=[(392, 180, 22, 14), (388, 182, 12, 20), (380, 184, 4, 20)], eye=(366, 164, 5))),
    "Eurasian minnow": ("fish", .08, reef("#8a8f5c", SLIM, (50, 34, .45), "#c8a87c", belly="#e8503c", marks=line("M96 168 H360", 9, "#4a4f3a") + line("M96 158 H350", 3, "#d9c86a"), d=(20, 32, 26), a=(14, 22, 20), pect=(312, 182, 32, 18), eye=(362, 162, 8), iris="#e8dca0")),
    "Gudgeon": ("fish", .13, reef("#9a9478", SLIM, (46, 34, .5), "#c2b48c", belly="#f0ecdc", marks=spots([(x, 164, 8) for x in range(112, 350, 27)], "#5a6a78"), d=(20, 32, 28), a=(13, 21, 18), pect=(312, 184, 34, 20), eye=(362, 160, 7), over=whiskers([(382, 182, 8, 20)], "#8a8468"))),
    "Common nase": ("fish", .35, reef("#8f9a94", CARP, (56, 48, .35), "#d9705a", belly="#f2f2ea", d=(22, 33, 30), a=(12, 21, 24), pect=(300, 194, 38, 22), eye=(354, 162, 7), iris="#f0c04c", over='<path d="M376 178 C392 172 404 176 402 184 L382 190Z" fill="#7a8580"/>' + line("M398 188 L372 190", 3, "#4a5450"))),
    "Common barbel": ("fish", .6, reef("#a08a54", [(60, 170, 11), (118, 170, 19), (192, 169, 31), (266, 169, 35), (330, 171, 30), (374, 175, 21), (402, 182, 8)], (54, 44, .38), "#c87a4c", belly="#f4e8c8", marks=spots_on([(60, 170, 11), (118, 170, 19), (192, 169, 31), (266, 169, 35), (330, 171, 30), (374, 175, 21), (402, 182, 8)], (.6, .2, -.1), 2.4, "#7a6838"), d=(22, 32, 32), a=(12, 19, 24), pect=(310, 192, 40, 22), eye=(372, 162, 5), over=whiskers([(404, 186, 14, 20), (384, 190, 10, 24)], "#a8804c", 4))),
    "Golden mahseer": ("fish", 1, reef("#d9a83c", CARP, (62, 52, .36), "#e8863c", belly="#f7e8b8", marks="".join(line(f"M{x} 128 q12 18 0 36 t0 36", 3, "#9a7420") for x in range(120, 330, 22)), d=(20, 32, 36), a=(12, 20, 26), pect=(304, 196, 44, 24), eye=(358, 162, 7), over=whiskers([(392, 186, 10, 18)], "#b8862c", 4))),
    "Soro brook carp": ("fish", .6, reef("#6a7a6c", CARP, (58, 48, .4), "#4f5a5c", belly="#c8cbb0", marks="".join(line(f"M{x} 128 q12 18 0 36 t0 36", 3.4, "#465448") for x in range(120, 330, 24)), d=(20, 32, 34), a=(12, 20, 24), pect=(304, 196, 42, 24), eye=(358, 162, 7), iris="#e8dca0", over=whiskers([(392, 186, 10, 18), (376, 190, 8, 18)], "#4a5850", 4))),
    "Rainbow darter": ("fish", .06, reef("#4f8f94", SLIM, (42, 28, .95), "#e8703c", belly="#f0904c", marks="".join(bar(x, 12, "#1f4f8c", 4) + bar(x + 14, 8, "#e8643c", 4) for x in range(100, 300, 30)), d=(20, 42, 34), a=(14, 23, 22), pect=(310, 186, 44, 34), pect_skin="#f0a060", eye=(362, 158, 8), iris="#e8c06a", spiny=True)),
    "European brook lamprey": ("eel", .15, eel("#7a8478", marks="".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#2c332c"/>' for x, y in ((352, 162), (340, 164), (328, 167), (316, 170), (304, 174), (292, 178), (280, 181))), belly="#dfe0d0", ribbon="#99a090", eye=(372, 156, 6), iris="#cfe0ea", mouth="M404 156 q8 10 -4 18", over='<ellipse cx="404" cy="167" rx="6" ry="11" fill="#b8604c"/><ellipse cx="405" cy="167" rx="3" ry="6" fill="#5a2420"/>')),
    "European eel": ("eel", .7, eel("#5f6540", belly="#e8d890", ribbon="#4a5034", eye=(376, 152, 5), over=fan("p", 326, 172, 168, 30, 22, fur("#4a5034"), 3))),
    "Hellbender": ("eel", .5, newt("#7a5f44", None, grid(SIDE_ + TOP_[::2], 5, "#523c28") + wavy(188, "#5f4832", 5, 150, 310), [(14, 176, 6), (74, 171, 17), (140, 169, 25), (206, 169, 32), (270, 169, 32), (322, 170, 29), (366, 171, 31), (398, 174, 18)], w=14, eye=(382, 158, 3.4))),
    "Japanese giant salamander": ("eel", 1.1, newt("#4f4238", None, grid(SIDE_ + TOP_[::2], 9, "#2a2420") + spots([(x, y - 14, 4) for x, y in SIDE_], "#75675a"), [(14, 176, 8), (74, 171, 21), (140, 169, 31), (206, 169, 39), (270, 169, 38), (322, 170, 35), (370, 171, 38), (408, 175, 22)], w=17, eye=(394, 156, 3.2))),
    "Alpine newt": ("eel", .1, newt("#4a5f8c", "#f0803c", wash("M60 176 C160 188 260 188 400 180 V190 C260 200 160 200 60 188Z", "#e8eaf0") + grid([(x, 188) for x in range(120, 400, 16)], 3, "#23283a"), sail="#5f78ac")),
    "Coastal tailed frog": ("turtle", .05, frog("#8a7a5c", grid([(20, -30), (-20, -26), (56, -20), (-46, -14), (0, -46), (40, -44)], 6, "#5a4c36") + line("M84 -6 C70 -20 40 -26 20 -22", 6, "#5a4c36"), w=.86)),
    "White-throated dipper": ("fly", .18, penguin("#5a4438", "#2c2a2c", "#5a5450", wash("M296 176 C318 150 350 158 390 172 V224 H290Z", "#fbf8ee"), 16, white="#8a5238")),
    "Torrent duck": ("fly", .43, penguin("#6f6a68", "#d9302c", "#d9402c", wash("M320 100 H400 V230 H330 C318 190 314 150 320 100Z", "#fbf8ee") + line("M376 152 C356 150 338 160 326 190 M384 146 C364 134 344 134 322 144", 6, "#23222a"), 32, white="#a8a29c")),
    "Water shrew": ("whale", .15, otter("#2f3038", "#e8e8e4", "", [(-30, 178, 2), (40, 175, 4), (100, 172, 10), (160, 168, 32), (226, 166, 40), (290, 165, 34), (340, 166, 25), (392, 172, 14)], nose="#c87a7a", foot="#8a7a74", eye=(354, 158, 5), ear=(316, 142))),
    "Eurasian otter": ("whale", 1.1, otter("#7a5638", "#cfb48c", wash("M320 178 C350 170 380 170 410 172 V220 H310Z", "#dcc6a4"))),
    "North American beaver": ("whale", 1.1, otter("#8a5a34", "#a8764a", "", [(74, 176, 14), (110, 173, 34), (166, 168, 51), (230, 166, 55), (292, 162, 45), (340, 156, 37), (382, 162, 22)], tail=shaded("tl", "M96 166 C60 150 10 148 -20 164 C-26 176 -22 186 -10 192 C30 200 70 196 98 188Z", *fur("#4a3c38"), line("M-20 160 L70 200 M10 150 L96 194 M-14 194 L60 148 M20 200 L92 156", 3, "#33292a")), foot="#4a3c38", ear=(316, 122), eye=(354, 146, 6), over='<path d="M384 178 h9 v13 h-9Z" fill="#f0a03c"/>')),
    "Freshwater shrimp": ("walk", .02, shrimp("#c8a878", "#a8844c", "".join(bar(x, 3, "#94703c", 6, 90, 250) for x in range(100, 320, 26)), "#c8a060", humped=18)),
    "Golden-ringed dragonfly nymph": ("eel", .04, nymph("#7a6844", [(-130, 0, 8), (-80, 0, 27), (-20, 0, 31), (30, 0, 26), (72, 0, 23), (104, 0, 27), (122, 0, 14)], [(0, 26, 0, 9), (-1, 22, 12, 7), (1, 22, 12, 7)], "#5a4a2c", "".join(line(f"M{x} -40 V4", 4, "#54452a") for x in range(-110, 10, 20)), 20)),
    "Mayfly nymph": ("eel", .015, nymph("#a89a5c", [(-110, 0, 6), (-60, 0, 13), (0, 0, 18), (44, 0, 24), (80, 0, 26), (110, 0, 30), (130, 0, 16)], [(0, 90, 0, 4), (-1, 84, 40, 4), (1, 84, 40, 4)], "#8a7c44", "".join(line(f"M{x} -40 V4", 3.4, "#7a6e3c") for x in range(-90, 10, 16)), 20)),
    "Reticulated hillstream loach": ("ray", .06, ray("#5a4a2c", "round", 10, line("M96 -10 L60 -30 L20 -14 L-20 -34 L-60 -14 L-90 -30 M70 -60 L30 -44 L-10 -64 L-50 -44 M60 -30 L30 -44 M20 -14 L-10 -30 M-20 -34 L-50 -44", 7, "#f0dca0"), (70, 26), 18, under=caudal("t", -156, 0, 0, 44, 34, 34, .8, fur("#7a6844"), 4) + shaded("tl", tube((-172, 0, 10), (-120, 0, 24), (-60, 0, 44)), *fur("#5a4a2c")))),

    # ---- rainforest river: Kalimantan, Sumatra and Papua ----
    "Asian arowana": ("fish", .8, reef("#d8432c", AROWANA, (44, 40, 1.05), "#b83020", belly="#f0a07a", marks=SCALES("#f0b050"), d=(6, 22, 30), a=(6, 28, 32), pect=(322, 190, 84, 20), eye=(364, 160, 8), over=ARO_MOUTH("#8a2418"))),
    "Clown featherback": ("eel", .8, feather("#9aa3a6", "".join(rings_on([(x, y)], 13, "#f2f4f2", "#23262a") for x, y in ((92, 176), (128, 174), (166, 176), (206, 178), (246, 178))))),
    "Giant snakehead": ("fish", .9, snakehead("#3a4550", "#e8e8e0", line("M84 166 q16 -10 32 0 t32 0 t32 0 t32 0 t32 0 t32 0 t32 0 t32 -2", 13, "#1b2026"))),
    "Wallago": ("fish", 1.4, cat("#a8b0ac", "#f0f0ec", "", [(20, 170, 6), (90, 170, 15), (172, 170, 27), (252, 170, 37), (318, 170, 37), (366, 172, 29), (400, 176, 15)], (46, 50, .3), (270, 30, 18, 12), None, (4, 28, 24), beard=[(398, 170, 70, -20), (394, 188, 40, 30)], eye=(364, 158, 5), over=line("M412 180 Q376 192 344 182", 4, "#5a6462"))),
    "Bala shark": ("fish", .3, reef("#b9c0c2", CARP, (66, 60, .3), "#f2d24c", belly="#f2f4f2", d=(20, 32, 58), a=(10, 20, 30), pect=(302, 192, 40, 20), eye=(358, 162, 10), iris="#f2e08a", tail_marks=line("M28 114 L72 166 M72 174 L28 226", 7, "#22252a"))),
    "Clown loach": ("fish", .25, reef("#f08a2c", [(84, 172, 13), (134, 171, 27), (198, 168, 43), (264, 168, 45), (324, 171, 36), (368, 177, 22), (396, 184, 9)], (54, 44, .4), "#d8341f", marks=bar(126, 28, "#22201f", 6) + bar(214, 38, "#22201f", 8) + bar(326, 26, "#22201f", -8), d=(20, 30, 26), a=(12, 20, 20), pect=(304, 200, 38, 22), eye=(346, 164, 5), over=whiskers([(394, 188, 16, 10), (388, 192, 10, 18), (378, 194, 2, 16)], "#c86a1c"))),
    "Tiger barb": ("fish", .06, reef("#e8b85c", STUBBY, (52, 46, .4), "#e8482c", belly="#f7e8c0", marks="".join(bar(x, w, "#22242a", 5) for x, w in ((108, 16), (176, 24), (264, 24), (338, 14))), d=(20, 32, 38), a=(11, 20, 28), pect=(300, 196, 34, 20), eye=(350, 162, 9))),
    "Banded archerfish": ("fish", .2, reef("#c9cfc8", [(98, 160, 13), (142, 164, 30), (200, 170, 50), (264, 172, 50), (324, 170, 34), (368, 166, 18), (396, 162, 7)], (46, 40, .9), "#4a4a44", belly="#f4f4ee", marks="".join(f'<path d="M{x} 90 H{x + 30} L{x + 22} 172 Q{x + 15} 182 {x + 8} 172Z" fill="#26282a"/>' for x in (130, 196, 262, 324)), d=(10, 24, 36), a=(9, 22, 36), pect=(306, 186, 40, 22), eye=(362, 158, 9), spiny=True)),
    "Indonesian tigerfish": ("fish", .4, reef("#e0b45c", [(104, 170, 15), (146, 170, 40), (200, 166, 64), (258, 166, 66), (318, 172, 46), (364, 180, 24), (398, 188, 8)], (46, 42, 1.05), "#c89a48", marks="".join(bar(x, w, "#2c2620", 6) for x, w in ((112, 14), (156, 24), (214, 24), (274, 20), (330, 10))), d=(12, 40, 34), a=(8, 20, 34), pect=(300, 196, 46, 26), eye=(352, 168, 8), spiny=True)),
    "Giant freshwater stingray": ("ray", 4, ray("#8f7a64", "round", 230, "", (72, 16), 8, under=shaded("ns", "M88 -20 C108 -18 126 -8 132 0 C126 8 108 18 88 20Z", *fur("#8f7a64")))),
    "False gharial": ("eel", 3.5, croc("#8a7048", "#e8d8ac", (96, 5), "".join(bar(x, 13, "#5a4628", 5, 90, 186) for x in range(20, 320, 44)))),
    "Asian water monitor": ("eel", 1.8, newt("#4a4c42", "#d8d0a0", "".join(rings_on([(x, 164)], 7, "#e0c860", "#3a3c34") for x in range(150, 330, 26)) + "".join(bar(x, 8, "#d8c060", 3, 150, 200) for x in range(40, 140, 24)), [(-60, 178, 3), (20, 174, 9), (100, 170, 17), (180, 168, 28), (252, 167, 29), (308, 161, 19), (356, 156, 19), (404, 164, 9)], legs_=14, eye=(376, 151, 5), over=line("M412 166 h22 l12 -7 M434 166 l12 7", 3, "#7a5a8a"))),
    "Asian small-clawed otter": ("whale", .8, otter("#7f6450", "#e0cdb0", wash("M310 178 C350 164 380 168 410 168 V220 H300Z", "#efe0c8"))),
    "Painted terrapin": ("turtle", .5, turtle("#a8a89c", "#8f8a6c", "#33322a", 5, long_arm=.62, head=.9, marks=wash("M124 -10 C136 -6 136 6 124 10 L160 4 V-4Z", "#e0402c"))),
    "Pig-nosed turtle": ("turtle", .6, turtle("#8a938f", "#7a857f", "#8a958f", 2, long_arm=.88, head=.95) + shaded("sn", tube((364, 170, 10), (392, 170, 7), (398, 170, 9)), *fur("#a3aca6")) + '<circle cx="402" cy="166" r="2.500" fill="#33322a"/><circle cx="402" cy="174" r="2.500" fill="#33322a"/>'),
    "Giant river prawn": ("walk", .5, shrimp("#7f9aa0", "#5a7a9a", "".join(bar(x, 5, "#5a7480", 6, 90, 250) for x in range(100, 320, 30)), "#a8c0c8", "#c87a4c", claws="".join(line(f"M286 {190 + k} L352 {222 + k * 2} L436 {204 + k * 2}", 8, c) + line(f"M430 {205 + k * 2} l44 -14 M430 {207 + k * 2} l44 0", 6, c) for k, c in ((0, "#2f5fb0"), (9, "#3f74cc"))))),
    "Reticulated python": ("eel", 5, eel("#c8a860", PYTHON, "".join(f'<path d="M{x - 15} {y} L{x} {y - 13} L{x + 15} {y} L{x} {y + 13}Z" fill="#6a5530" stroke="#2a241c" stroke-width="4"/>' for x, y in ((44, 157), (84, 173), (124, 189), (164, 186), (204, 174), (244, 158), (284, 154), (322, 161))), eye=(378, 164, 4.5), iris="#e8843c", over=line("M408 172 h18 l10 -6 M426 172 l10 6", 2.6, "#7a2f3a") + line("M392 165 L340 158", 4, "#2a241c"))),
    # Amazon
    "Arapaima": ("fish", 2.5, snakehead("#6a7468", "#c8c4b0", "".join(line(f"M{x} 128 q10 20 0 42 t0 40", 5, "#c8442c") for x in range(74, 230, 22)), [(50, 170, 13), (104, 170, 24), (178, 168, 38), (254, 168, 42), (320, 168, 34), (370, 166, 22), (404, 162, 10)], (34, 30, 1.1), "#7a3a30", (3, 22, 30), (3, 18, 26))),
    "Silver arowana": ("fish", .9, reef("#c9d2d4", AROWANA, (34, 28, 1.05), "#a8b4b8", belly="#f0f2ee", marks=SCALES("#f0a8b0"), d=(4, 32, 26), a=(4, 36, 28), pect=(322, 190, 84, 20), eye=(364, 160, 9), over=ARO_MOUTH("#7a868a"))),
    "Amazon river dolphin": ("whale", 2.3, shaded("beak", "M370 164 C396 166 440 170 472 174 C476 180 472 184 466 184 C430 186 396 188 368 190Z", *fur("#e89aa8"), line("M470 178 L374 180", 3, "#a85a6c")) + whale("#e89aa8", "#f7c8d0", [(64, 172, 8), (112, 171, 21), (182, 168, 39), (254, 167, 45), (312, 164, 40), (350, 160, 34), (380, 168, 22)], (208, 18, 90, 20), eye_=(362, 166, 3.6), mouth="M372 180 h1", pect=(292, 64, 42))),
    "Tucuxi": ("whale", 1.4, beak("#8a98a6") + whale("#8a98a6", "#f2dcd8", d=(214, 34, 48, 18), mouth="M386 178 h1")),
    "Redtail catfish": ("fish", 1.1, cat("#4a4540", "#f7f2e0", grid(SIDE_[::3], 3, "#2a2624"), None, (60, 52, .4), (246, 54, 40, 20), (130, 20, 30, 14), None, "#d8402c", beard=[(388, 176, 74, -10), (384, 190, 46, 26)])),
    "Tiger shovelnose catfish": ("fish", 1, cat("#a8a894", "#f4f2e6", "".join(bar(x, 9, "#26282a", -10) for x in range(80, 330, 26)), [(50, 171, 8), (108, 171, 16), (182, 170, 28), (254, 169, 33), (320, 171, 29), (380, 176, 19), (432, 181, 11)], (54, 48, .35), eye=(352, 158, 4.5), beard=[(424, 176, 60, -20), (410, 190, 40, 30), (396, 192, 18, 32)])),
    "Tambaqui": ("fish", .8, reef("#5a5a40", DISC, (54, 56, .5), "#33332c", belly="#26261f", low=.35, d=(20, 32, 32), a=(10, 24, 28), pect=(304, 200, 40, 22), eye=(352, 164, 8), over='<path d="M368 190 l5 8 l4 -8 l4 8 l4 -9" fill="#fff"/>')),
    "Peacock bass": ("fish", .6, reef("#a8b03c", CARP, (54, 46, .95), "#e8843c", belly="#f0b84c", marks="".join(bar(x, 16, "#2f3a26", 5, 60, 184) for x in (164, 224, 284)), d=(14, 42, 36), a=(9, 20, 26), pect=(304, 194, 42, 26), eye=(356, 162, 9), iris="#e8382c", tail_skin="#c8b83c", tail_marks='<circle cx="68" cy="154" r="13" fill="#f7e07a"/><circle cx="68" cy="154" r="9" fill="#1f2320"/>')),
    "Payara": ("fish", .7, reef("#a9b8bf", [(70, 170, 10), (124, 170, 20), (194, 170, 34), (264, 170, 40), (324, 168, 34), (368, 162, 24), (396, 154, 11)], (56, 50, .6), "#6a7880", belly="#f0f4f4", d=(22, 31, 32), a=(6, 26, 26), pect=(312, 190, 46, 20), eye=(364, 154, 10), over=line("M404 158 L362 186", 3.4, "#4a565c") + '<path d="M382 170 l5 -34 l6 28Z M372 178 l4 -14 l5 10Z M394 164 l3 -12 l4 8Z" fill="#fff"/>')),
    "Ocellate river stingray": ("ray", .8, ray("#8a7a54", "round", 60, "".join(rings_on([(x, y)], r + 3, "#33291c", "#f0953c") for x, y, r in RAY_SPOTS), (66, 22), 14, fins=False)),
    "Giant otter": ("whale", 1.7, otter("#5a3a28", "#6d4a34", spots([(330, 188, 9), (346, 182, 8), (362, 184, 7), (318, 194, 7), (374, 178, 6)], "#f2e2c0"), [(-60, 178, 12), (30, 175, 18), (110, 172, 25), (188, 169, 36), (258, 168, 38), (314, 162, 31), (354, 157, 28), (386, 162, 18)])),
    "Green anaconda": ("eel", 5, eel("#6a7040", ANACONDA, spots([(44, 158, 8), (74, 168, 9), (104, 178, 11), (136, 188, 12), (170, 184, 13), (204, 174, 13), (238, 162, 13), (272, 152, 12), (306, 156, 11), (336, 164, 9)], "#23261a"), "#d8c068", eye=(380, 163, 4), over=line("M394 162 L346 166", 5, "#d88a3c") + line("M408 174 h16 l10 -6 M424 174 l10 6", 2.6, "#33222a"))),
    "Black caiman": ("eel", 4, croc("#3a3c38", "#d8cfa8", (50, 10), "".join(bar(x, 8, "#a89c5c", 4, 130, 184) for x in range(20, 320, 40)))),
    "Yellow-spotted river turtle": ("turtle", .45, turtle("#6a6a58", "#5a5644", "#3a382c", 5, long_arm=.62, head=.95, marks=spots([(136, -13, 5), (118, -18, 5), (146, 0, 5), (118, 0, 4), (136, 13, 5), (118, 18, 5)], "#f2d23c"))),
    "Mata mata": ("turtle", .45, line("M396 170 h30", 11, "#8a6440") + line("M382 146 l16 -16 M362 140 l6 -20 M382 194 l16 16 M362 200 l6 20", 8, "#7a5636") + turtle("#8a6440", "#6a4a30", "#432e1e", 4, ridges=True, long_arm=.58, head=1.5)),
    "Surinam toad": ("turtle", .15, frog("#8a7458", grid([(20, -30), (-10, -34), (-36, -22), (46, -30), (0, -10), (-28, -4), (28, -8), (54, -10)], 7, "#6a5640"), belly_w=74, w=1.1, bulge=5, web="#a08a6a")),
    # Congo
    "Goliath tigerfish": ("fish", 1.3, reef("#8f9ca0", [(66, 170, 12), (124, 170, 23), (194, 168, 38), (264, 167, 43), (326, 168, 37), (372, 171, 26), (404, 174, 14)], (68, 66, .3), "#e0703c", belly="#eef0ec", marks="".join(line(f"M84 {y} H340", 3, "#4a565c") for y in (146, 158, 170)), d=(24, 33, 40), a=(10, 18, 28), pect=(308, 192, 44, 20), eye=(364, 160, 7), over="".join(f'<path d="M{x} {y} l6 {h} l6 {-h}Z" fill="#fff" stroke="#8f9ca0" stroke-width="1.500"/>' for x, y, h in ((404, 174, 18), (390, 177, 20), (376, 180, 20), (397, 192, -17), (383, 195, -17), (369, 198, -16))))),
    "Freshwater butterflyfish": ("fish", .1, edge("w0", SLIM, 26, 44, 10, fur("#6a5030"), 1, .5, 3) + reef("#a08048", [(96, 170, 12), (140, 170, 26), (204, 170, 40), (268, 168, 40), (324, 164, 32), (366, 158, 21), (392, 152, 8)], (56, 40, 1.2), "#b89a5c", marks=grid(SIDE_, 5, "#5f4628"), d=(8, 16, 26), a=(8, 20, 34), pect=(286, 168, 12, 8), eye=(364, 150, 8), over=shaded("wg", "M306 180 C290 140 240 116 176 120 C180 134 190 138 184 148 C196 152 200 158 198 168 C216 170 226 176 230 188 C258 196 288 196 306 180Z", *fur("#c8a868"), line("M296 176 L186 124 M294 180 L192 150 M294 184 L206 170", 4, "#6a5030")) + line("M262 206 q-20 50 -60 70 M272 206 q-6 56 -34 84", 3.4, "#8a6c40"))),
    "Elephantnose fish": ("fish", .23, reef("#3a322e", [(70, 170, 6), (122, 170, 14), (190, 168, 36), (256, 168, 42), (318, 168, 34), (360, 172, 23), (386, 180, 12)], (40, 40, .3), "#2c2624", marks=line("M170 120 Q182 168 170 220 M214 118 Q226 168 214 220", 6, "#d8c8b0"), d=(9, 22, 28), a=(9, 24, 28), pect=(308, 190, 40, 20), eye=(356, 160, 5), over=shaded("tk", tube((380, 180, 11), (404, 192, 8), (424, 210, 5), (430, 218, 4)), *fur("#3a322e")))),

    # ---- fish pond: the ones people keep ----
    "Koi": ("fish", .6, reef("#fbf6ee", CARP, (62, 48, .5), "#f4ece0", marks=wash("M330 90 C320 130 326 164 350 172 C372 172 380 150 372 110Z M226 90 C216 130 214 176 244 186 C276 190 292 160 286 100Z M130 110 C124 146 130 176 152 178 C174 172 178 140 172 110Z", "#e8482c"), d=(18, 36, 30), a=(12, 19, 24), pect=(304, 196, 52, 30), eye=(360, 164, 6), iris="#e8c86a", over=whiskers([(392, 188, 14, 12), (382, 190, 6, 16)], "#e8c8a0", 4))),
    "Goldfish": ("fish", .2, reef("#f58a1e", OVAL, (74, 54, .45), "#f7a84a", belly="#fbc46a", marks=SCALES("#d96a10"), d=(16, 38, 36), a=(11, 19, 26), pect=(304, 194, 40, 24), eye=(356, 162, 8), iris="#fbe8b0")),
    "Black moor goldfish": ("fish", .15, reef("#2f2c30", ROUND, (120, 84, .5), "#3f3b42", marks=SCALES("#4a464e"), d=(18, 34, 56), a=(12, 20, 40), pect=(300, 202, 44, 28), eye=(352, 158, 1), over='<circle cx="352" cy="158" r="21" fill="#3f3b42"/><circle cx="355" cy="156" r="17" fill="#55505a"/>' + look(358, 156, 11, "#c8a04c", INKY))),
    "Oranda goldfish": ("fish", .2, reef("#fbf2ea", ROUND, (120, 84, .5), "#fff8f0", marks=SCALES("#ecd8c8"), d=(18, 34, 56), a=(12, 20, 40), pect=(300, 202, 44, 28), eye=(352, 166, 8), iris="#f0d8a0", over="".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((318, 118, 17, "#d8381c"), (342, 122, 18, "#d8381c"), (362, 136, 15, "#d8381c"), (322, 112, 11, "#f0563a"), (340, 116, 12, "#f0563a"), (358, 130, 9, "#f0563a"))))),
    "Siamese fighting fish": ("fish", .065, reef("#2f4fc8", [(120, 170, 12), (156, 170, 21), (208, 169, 29), (268, 169, 32), (322, 170, 27), (362, 170, 19), (390, 168, 9)], (122, 92, 1.12), "#4a6ff0", marks=SCALES("#6f94ff"), d=(8, 34, 84), a=(4, 34, 78), pect=(306, 184, 40, 20), eye=(364, 162, 8), iris="#e8d8a0", over=line("M274 196 q-6 52 -36 92 M286 196 q0 50 -22 90", 6, "#d8344a"))),
    "Guppy": ("fish", .04, reef("#8fa8b0", [(120, 170, 14), (158, 170, 20), (210, 170, 29), (266, 171, 31), (318, 170, 25), (358, 167, 16), (384, 164, 7)], (126, 84, 1.1), "#f0702c", belly="#e8ece8", marks=spots([(170, 160, 8), (214, 176, 9), (258, 158, 8)], "#e8503c") + spots([(192, 174, 6), (238, 162, 7), (290, 172, 6)], "#3fb0d8"), d=(12, 22, 58), a=(12, 18, 16), pect=(300, 174, 30, 18), eye=(356, 160, 8), tail_marks=grid([(20, 130), (46, 148), (16, 164), (48, 180), (22, 200), (66, 160), (68, 186), (0, 146), (0, 186)], 8, "#2a2c5c"))),
    "Southern platyfish": ("fish", .05, reef("#f0502c", STUBBY, (56, 42, 1.1), "#e03c1c", belly="#f7a070", d=(20, 32, 32), a=(12, 19, 20), pect=(298, 184, 36, 22), eye=(350, 160, 10), tail_skin="#26262c")),
    "Green swordtail": ("fish", .1, shaded("sw", "M92 180 C50 196 -20 200 -92 190 C-30 186 20 176 60 164Z", *fur("#f2b83c"), line("M-92 190 C-20 198 50 194 92 182", 5, "#26262c")) + reef("#7fae7a", SLIM, (52, 40, 1.05), "#c8c88a", belly="#eef0dc", marks=line("M96 168 H376", 7, "#d9402c"), d=(18, 30, 36), a=(13, 19, 16), pect=(308, 182, 34, 20), eye=(360, 160, 8))),
    "Sailfin molly": ("fish", .1, edge("sail", CARP, 12, 38, lambda t: 78, fur("#5a7a8a"), 1, .45, 7) + reef("#7a9aa0", CARP, (56, 46, 1.1), "#e89a4c", belly="#e8d8b0", marks=spots_on(CARP, (.7, .45, .2, -.05), 3, "#2f4a52", 6, 42, 4), d=(14, 20, 4), a=(12, 18, 18), pect=(302, 186, 36, 22), eye=(360, 164, 8), iris="#d8e0c0")),
    "Neon tetra": ("fish", .035, reef("#7f8f7a", SLIM, (46, 36, .4), "#e0e8e4", belly="#e8362c", marks=wash("M90 158 C180 148 280 148 384 156 V172 C280 170 180 172 90 176Z", "#2fb8f0") + wash("M250 184 C300 178 360 176 400 178 V230 H240Z", "#eef0ea"), d=(18, 27, 26), a=(10, 21, 18), pect=(306, 182, 28, 16), eye=(364, 164, 9), iris="#bff0ff")),
    "Rummy-nose tetra": ("fish", .045, reef("#b8c8c4", SLIM, (50, 40, .4), "#e8eeee", belly="#f2f6f4", marks=wash("M334 90 C326 150 330 200 342 240 H420 V90Z", "#e0302c"), d=(18, 27, 26), a=(10, 21, 18), pect=(304, 182, 28, 16), eye=(364, 162, 8), iris="#f7e0c0", tail_marks=line("M56 144 L70 156 M56 196 L70 184", 8, "#22242a"))),
    "Congo tetra": ("fish", .08, reef("#5f9ac0", CARP, (74, 50, .6), "#b8a8c8", belly="#c8d4e0", marks=wash("M80 156 C180 144 280 146 400 158 V176 C280 172 180 172 80 178Z", "#f0b84c") + SCALES("#4a7a9c"), d=(18, 27, 66), a=(8, 22, 44), pect=(304, 190, 32, 18), eye=(358, 162, 10), iris="#d8eef0")),
    "Blue discus": ("fish", .15, reef("#e8843c", DISC, (46, 40, 1), "#d8602c", marks="".join(line(f"M100 {y} q20 -12 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0", 6, "#3fc0d8") for y in range(100, 246, 21)) + bar(340, 12, "#3a2a20", 8), d=(5, 46, 30), a=(5, 32, 30), pect=(300, 180, 40, 22), eye=(350, 164, 9), iris="#e8382c")),
    "Oscar": ("fish", .3, reef("#3a3f36", OVAL, (46, 42, 1.1), "#2f332c", marks=wash("M110 176 C140 160 160 190 186 180 C210 168 220 196 250 186 C276 178 290 204 330 192 L320 230 H120Z M200 130 q20 14 40 -2 q18 -12 34 6 q-30 20 -74 -4Z", "#e8642c"), d=(7, 40, 32), a=(7, 26, 32), pect=(300, 188, 44, 28), eye=(354, 160, 9), iris="#e8502c", over='<circle cx="116" cy="162" r="13" fill="#f0843c"/><circle cx="116" cy="162" r="9" fill="#1f211d"/>')),
    "Ram cichlid": ("fish", .05, reef("#f0c84c", OVAL, (50, 42, 1), "#f0a060", marks=wash("M90 176 C160 160 240 180 250 230 H100Z", "#b8a8e0") + grid(SIDE_[:9], 4, "#3fc8f0") + bar(334, 13, "#23232a", 8) + '<circle cx="246" cy="152" r="17" fill="#23232a"/>', d=(8, 40, 42), a=(8, 24, 30), pect=(300, 188, 36, 22), eye=(346, 160, 9), iris="#e8382c", spiny=True)),
    "Electric yellow cichlid": ("fish", .1, reef("#fbdc2c", CARP, (48, 40, 1.05), "#f7e04a", d=(8, 42, 28), a=(8, 21, 26), pect=(302, 190, 40, 24), eye=(358, 162, 8), iris="#f7f0c0", over=line("M136 128 C190 96 280 92 330 118", 7, "#1f2024"))),
    "Zebrafish": ("fish", .04, reef("#e8dca0", SLIM, (54, 38, .45), "#d8d8b0", belly="#f4f2e2", marks="".join(line(f"M84 {y} C180 {y - 5} 280 {y - 5} 340 {y}", 6, "#2f4a9c") for y in (152, 165, 178, 191)), d=(14, 24, 24), a=(10, 21, 24), pect=(306, 180, 30, 16), eye=(362, 160, 8), iris="#f0e8b8")),
    "Cherry barb": ("fish", .05, reef("#d8302c", SLIM, (50, 38, .5), "#c8241f", belly="#e8605a", marks=line("M96 168 H384", 9, "#5a1c1a"), d=(20, 31, 30), a=(12, 20, 20), pect=(306, 184, 30, 18), eye=(362, 160, 8))),
    "Harlequin rasbora": ("fish", .045, reef("#e89a7a", STUBBY, (50, 44, .45), "#e0563c", belly="#f7d0b0", marks=wash("M96 164 L230 134 Q250 170 226 208 L96 178Z", "#23283c"), d=(20, 31, 34), a=(11, 20, 24), pect=(300, 186, 30, 18), eye=(350, 162, 9), iris="#f0e0a0")),
    "Red-tailed black shark": ("fish", .15, reef("#26242a", CARP, (62, 50, .4), "#26242a", tail_skin="#e8362c", d=(18, 33, 54), a=(11, 20, 28), pect=(302, 196, 42, 24), eye=(360, 164, 5), over=whiskers([(392, 188, 12, 14), (382, 190, 4, 16)], "#4a4650"))),
    "Pearl gourami": ("fish", .1, reef("#b89a84", OVAL, (48, 42, .6), "#d8b8a0", belly="#f08a4c", marks=grid(FLANK, 5, "#f7f0e4") + grid([(x + 14, y + 11) for x, y in FLANK], 4, "#f7f0e4") + line("M110 170 H370", 4, "#4a3a30"), d=(14, 28, 46), a=(3, 30, 40), pect=(302, 186, 34, 20), eye=(356, 162, 8), iris="#f0a04c", over=line("M282 214 q-20 50 -70 66 M292 212 q-10 60 -48 82", 3.4, "#f0884c"))),
    "Dwarf gourami": ("fish", .07, reef("#3fa8c8", OVAL, (44, 40, 1.05), "#e8643c", marks="".join(bar(x, 10, "#e0402c", -10) for x in range(110, 340, 24)), d=(8, 34, 30), a=(4, 32, 30), pect=(302, 188, 34, 20), eye=(356, 162, 8), iris="#e8402c", over=line("M282 216 q-14 40 -48 62 M292 214 q-6 48 -30 70", 3.4, "#f0884c"))),
    "Giant gourami": ("fish", .5, reef("#8f8a72", DISC, (50, 46, 1.1), "#6f6a56", belly="#e8dcb0", marks="".join(bar(x, 9, "#6a654f", 6) for x in range(140, 330, 28)), d=(12, 36, 30), a=(4, 30, 32), pect=(300, 192, 44, 26), eye=(352, 168, 7), over=line("M280 236 q-16 40 -56 62", 4, "#c8b888") + wash("M376 172 C392 166 404 172 402 182 C396 190 382 190 374 186Z", "#b8a88c"))),
    "Kissing gourami": ("fish", .2, reef("#f0b8a8", OVAL, (46, 42, 1), "#f7d0c4", belly="#fbe4dc", marks=SCALES("#e0a090"), d=(6, 38, 26), a=(6, 28, 26), pect=(302, 188, 36, 22), eye=(354, 162, 8), iris="#f7e8c0", over=shaded("kiss", "M380 160 C396 156 410 162 410 168 C404 172 404 176 410 180 C410 188 394 192 380 188Z", *fur("#e88a84")))),
    "Nile tilapia": ("fish", .35, reef("#8f979a", OVAL, (46, 44, 1.05), "#7a7f84", belly="#d8d4c8", marks="".join(bar(x, 11, "#6a7074", 5, 60, 210) for x in range(130, 330, 30)), d=(8, 40, 32), a=(9, 22, 28), pect=(302, 188, 52, 22), eye=(356, 162, 8), iris="#e8b04c", spiny=True, tail_marks="".join(line(f"M{x} {170 - h} V{170 + h}", 4, "#e0c8c0") for x, h in ((72, 26), (84, 20))))),
    "Walking catfish": ("fish", .3, cat("#4a4c4a", "#c8c4b4", grid(SIDE_[::3], 2.6, "#d8d4c0"), [(66, 171, 9), (122, 171, 16), (190, 171, 24), (258, 171, 30), (318, 172, 31), (364, 175, 25), (396, 179, 14)], (44, 30, 1.15), None, None, (3, 32, 22), beard=[(394, 174, 60, -26), (390, 184, 62, 8), (380, 190, 36, 30), (366, 194, 14, 36)])),
    "Striped snakehead": ("fish", .4, snakehead("#5a5240", "#f0e4c0", "".join(f'<path d="M{x} 150 L{x + 16} 146 L{x + 4} 200 L{x - 10} 200Z" fill="#33301f"/>' for x in range(110, 330, 32)))),
    "Boeseman's rainbowfish": ("fish", .1, reef("#f08a1e", OVAL, (52, 42, .55), "#f7a03c", marks=wash("M262 60 C250 130 250 200 262 280 H420 V60Z", "#3f64a8") + wash("M236 60 C224 130 224 200 236 280 H266 C254 200 254 130 266 60Z", "#6a7a70") + SCALES("#d8c0a0"), d=(8, 34, 26), a=(4, 26, 28), pect=(304, 184, 32, 18), eye=(356, 162, 9), iris="#f0f0d8")),
    "Threadfin rainbowfish": ("fish", .035, line("M214 122 C190 80 130 50 60 46 M226 120 C210 70 160 34 100 20 M196 222 C160 270 100 292 40 290 M214 224 C190 280 140 308 86 314", 6, "#2a2624") + reef("#d8b89a", CARP, (62, 52, .3), "#e8604c", belly="#f0e4d4", marks="".join(bar(x, 5, "#8a5a4c", 5) for x in range(110, 330, 30)), d=(24, 30, 40), a=(9, 20, 22), pect=(302, 184, 30, 16), eye=(358, 162, 9), iris="#c8e8f0")),
    "Suckermouth catfish": ("fish", .35, reef("#5a4a38", SCULPIN, (62, 52, .5), "#6a5842", marks=grid(SIDE_ + TOP_, 5, "#33291e") + SCALES("#7a6850"), d=(20, 36, 64), a=(14, 20, 18), pect=(306, 200, 60, 30), eye=(352, 146, 6), iris="#e0b04c", over=shaded("sm", "M372 196 C386 192 404 196 404 204 C396 212 378 212 368 206Z", *fur("#b89a7a")))),
    "Bronze corydoras": ("fish", .065, reef("#b87a4c", STUBBY, (50, 42, .5), "#e0b088", belly="#f4dcc4", marks=wash("M96 150 C180 140 260 140 330 150 L320 168 C240 160 170 160 96 170Z", "#4a6a5c"), d=(24, 32, 40), a=(12, 18, 20), pect=(302, 206, 40, 24), eye=(348, 156, 10), iris="#e8b04c", over=whiskers([(384, 190, 18, 12), (380, 192, 8, 18)], "#d89a70", 4))),
    "Ghost catfish": ("fish", .07, reef("#d4e8e8", [(50, 172, 6), (110, 171, 14), (186, 169, 25), (258, 168, 30), (322, 168, 27), (364, 169, 20), (392, 171, 11)], (50, 36, .35), "#e4f2f2", marks=line("M60 172 C160 166 260 162 318 164", 5, "#8fa8a8") + "".join(line(f"M{x} 150 L{x - 8} 190", 2.4, "#a4bcbc") for x in range(100, 310, 13)) + wash("M296 156 C330 150 346 176 332 190 C312 194 296 180 296 156Z", "#c89aa0"), d=(37, 40, 12), a=(3, 34, 18), pect=(312, 182, 32, 18), eye=(366, 162, 8), iris="#f0f0e0", over=whiskers([(396, 166, 56, -34), (396, 172, 60, -16)], "#8fa8a8", 3.2))),
    "Kuhli loach": ("eel", .08, eel("#f0b87a", None, rings([(18, 186, 4), (62, 160, 13), (120, 168, 20), (186, 190, 23), (252, 182, 24), (314, 160, 25), (362, 156, 22), (396, 162, 11)], 6, 3, "#4a2c1c", 2, 54), eye=(376, 152, 5), over=whiskers([(402, 170, 14, 10), (396, 172, 6, 16)], "#c8884c"))),
    "Pea puffer": ("fish", .025, reef("#c8c44c", [(100, 172, 10), (138, 172, 24), (196, 170, 50), (256, 170, 58), (316, 170, 48), (358, 170, 32), (386, 173, 17)], (52, 28, 1.1), "#d8d88a", belly="#f7f2c8", marks=spots([(150, 160, 11), (196, 146, 14), (214, 178, 12), (260, 138, 14), (276, 172, 13), (322, 142, 11)], "#33402c"), d=(12, 21, 30), a=(12, 19, 24), pect=(300, 178, 34, 26), eye=(350, 156, 12), iris="#e87a3c")),
    "African clawed frog": ("turtle", .11, frog("#7a8060", grid([(20, -30), (-10, -38), (-36, -22), (46, -26), (0, -10), (-28, -4), (28, -8)], 7, "#565c42"), belly_w=62, w=1.25, bulge=5, claws=True, web="#a8ac8a")),
    "Crab-eating frog": ("turtle", .08, frog("#8a7a4c", grid([(24, -30), (-10, -36), (-36, -22), (50, -22), (4, -14), (-30, -8)], 8, "#4f4628") + line("M92 0 H-70", 7, "#c8b878"), belly_w=52)),
    "Red-eared slider": ("turtle", .25, turtle("#5f7a4a", "#5a6a3c", "#c8c85c", 5, long_arm=.62, head=.95, marks=line("M84 -8 L160 -5 M84 4 L160 3", 3, "#e0dc6a")) + "".join(line(f"M336 {170 + q * 15} h15", 6, "#e0342c") for q in (-1, 1))),
    "Asian softshell turtle": ("turtle", .6, shaded("sn", tube((330, 170, 15), (366, 170, 13), (392, 170, 6), (406, 170, 5)), *fur("#8a8a62")) + turtle("#8a8a62", "#7a7a50", "#6f6f48", 1, long_arm=.6, head=.8, marks=spots([(120, -8, 3), (130, 8, 3)], "#d8d08a"))),
    "Axolotl": ("eel", .25, "".join(soft.frond([(338, 156), (x, y + 22), (x - 8, y)], 11, "#d8486c", 6, 3) for x, y in ((330, 104), (306, 112), (288, 128)))
                + newt("#f7b8c4", "#fbdce2", "", [(14, 176, 5), (74, 171, 15), (140, 169, 23), (206, 169, 29), (270, 169, 29), (322, 168, 29), (366, 169, 33), (398, 172, 19)], sail="#fbd0d8", eye=(376, 160, 5), iris="#2a2422")),
    "Cherry shrimp": ("walk", .03, shrimp("#e03a34", "#c82c2c", spots([(120, 180, 5), (160, 150, 5), (200, 140, 5), (240, 160, 5), (280, 146, 5)], "#f48a7c"), "#f0a8a0", humped=8)),
}
