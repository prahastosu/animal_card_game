"""More animals drawn for the game, one tool per body type. SEA holds (name, movement, length in metres, drawing); same canvas and rules as draw.py."""
from math import cos, pi, sin

from draw import *  # noqa: F403 -- first, it puts the card tools on the path
import _soft as soft

WHITE = "#f8f7f2"


# ---- open-water fish ----
def swift(skin, belly="#eef1f0", p=None, tail=(52, 58, .3), d1=(262, 30, 40, 22), d2=(196, 26, 22, 20), anal=(190, 24, 20, 18), finlets=None, fins=None, marks="", eye=(356, 162, 6), iris="#e9ecec", pect=(300, 178, 48, 16),
          mouth=None, low=.95, deep=.55, over="", under="", pelvic=True):
    """Tuna, mackerel, herring: spindle body, stiff fins, forked tail. Fins are (x, height, base, sweep)."""
    p = p or [(84, 170, 6), (128, 170, 17), (192, 169, 35), (258, 168, 43), (318, 169, 35), (366, 171, 20), (396, 173, 7)]
    t, f = fur(skin), fur(fins or skin)
    x, y, _ = p[0]
    small = "".join(fin(f"fl{i}{s}", a, side(p, a, s) - s * 2, 0, 9, 9, 7, fur(finlets), s > 0) for i, a in enumerate(range(int(x) + 14, d2[0] - 14, 14)) for s in (-1, 1)) if finlets else ""
    end = p[-1]
    return (under + caudal("t", x + 6, y, 0, tail[0], tail[1], tail[1], tail[2], f, 0) + small
            + "".join(fin(n, a[0], side(p, a[0]) + 4, 0, a[2], a[1], a[3], f) for n, a in (("d1", d1), ("d2", d2)) if a) + (fin("an", anal[0], side(p, anal[0], 1) - 4, 0, anal[2], anal[1], anal[3], f, True) if anal else "")
            + (fin("pv", 280, side(p, 280, 1) - 4, 0, 16, 18, 14, f, True) if pelvic else "")
            + trunk("body", p, t, belly, marks, low=low, deep=deep) + (fan("p", pect[0], pect[1], 168, pect[2], pect[3], far(f), 0) if pect else "")
            + line(mouth or f"M{end[0] + 3:.0f} {end[1] + 2:.0f} q-10 7 -22 6", 3, mix(skin, "#1e120c", .55)) + look(*eye, iris, INKY) + over)


def billfish(skin, belly="#eef1f3", d=60, bill=104, marks="", tail=74, long_fin=True):
    p = [(70, 170, 7), (122, 170, 17), (192, 168, 32), (270, 167, 39), (330, 168, 31), (372, 171, 18), (398, 173, 8)]
    dark = fur(mix(skin, "#0c1030", .35))
    spear = f'<path d="M384 162 L{396 + bill} 171 L390 180Z" fill="{dark[1]}"/><path d="M384 162 L{396 + bill} 171 L388 168Z" fill="{dark[0]}"/>'
    back = (edge("sail", p, 20, 54, lambda t: 12 + d * max(0, t - .55) * 2, dark, 1, .5, 5) if long_fin else "") + fin("d1", 318, side(p, 318) + 5, 0, 44, d, 30, dark)
    return (spear + swift(skin, belly, p, (60, tail, .16), None, (118, 12, 14, 10), (196, 30, 26, 20), fins=mix(skin, "#0c1030", .35), marks=marks, eye=(366, 164, 7), under=back, mouth="M402 180 q-14 6 -32 2", pect=(306, 184, 66, 15), pelvic=False)
            + (line("M300 200 q-26 22 -58 26", 3.5, dark[1]) if long_fin else ""))


# ---- long bodies ----
def eel(skin, p=None, marks="", belly=None, ribbon=None, eye=None, iris="#e9e2c0", mouth=None, over="", h=13):
    """Eels and sea snakes; `ribbon` colours a fin along the back."""
    p = p or [(18, 186, 4), (62, 160, 13), (120, 168, 20), (186, 190, 23), (252, 182, 24), (314, 160, 25), (362, 156, 22), (396, 162, 11)]
    x, y, r = p[-1]
    return ((edge("rb", p, 3, 56, h, fur(ribbon), 1, .3, 0) + edge("ra", p, 3, 34, h * .7, fur(ribbon), -1, .3, 0) if ribbon else "") + trunk("body", p, fur(skin), belly, marks)
            + line(mouth or f"M{x + r * .7:.0f} {y + 5} q-20 9 -42 0", 3.4, mix(skin, "#1e120c", .6)) + look(*(eye or (x - 24, y - 11, 5)), iris, INKY) + over)


SNAKE = [(26, 150, 5), (52, 160, 12), (80, 172, 11), (136, 194, 15), (200, 176, 18), (262, 154, 18), (322, 162, 15), (364, 174, 12), (392, 172, 8)]


# ---- seen from above, head to the right ----
def above(art):
    """Mirror the upper half. Its shapes reach below the midline and are cut there, so no shadow runs down the back."""
    return at(230, 170, 0, '<clipPath id="upper"><path d="M-400 -300 H400 V.5 H-400Z"/></clipPath>' + mirror(f'<g clip-path="url(#upper)">{art}</g>', "1 -1"))


FLAT = {"diamond": "M112 60 V0 C96 -22 60 -54 14 -112 C-14 -112 -44 -88 -70 -48 C-86 -28 -96 -12 -98 4 V60Z", "round": "M104 60 V0 C102 -50 60 -92 0 -92 C-56 -90 -92 -50 -96 4 V60Z",
        "wings": "M94 60 V-18 C80 -30 62 -28 52 -36 C30 -84 -10 -128 -62 -142 C-56 -96 -66 -50 -94 -12 V4Z", "kite": "M128 60 V0 C108 -14 86 -30 60 -52 C36 -80 16 -106 -8 -108 C-30 -92 -52 -60 -70 -32 C-80 -18 -88 -8 -90 4 V60Z",
        "butterfly": "M74 60 V0 C62 -24 30 -58 -8 -150 C-30 -140 -50 -84 -66 -34 L-74 4 V60Z"}


def ray(skin, shape, tail=140, marks="", eyes=(66, 20), w=8, under="", tail_marks="", fins=False):
    t = fur(skin)
    whip = shaded("whip", tube((-96 - tail, -8, 1.5), (-96 - tail * .5, 6, w * .5), (-70, 0, w)), *t, tail_marks)
    return (at(230, 170, 0, under + whip + ("".join(fin(f"tf{i}", x, -4, 0, 20, 18, 12, t) for i, x in enumerate((-96 - tail * .55, -96 - tail * .85))) if fins else "")) + above(shaded("pv", "M-70 -6 C-82 -30 -110 -44 -124 -34 C-122 -16 -104 -2 -80 4Z", *far(t)) + shaded("w", FLAT[shape], *t, marks))
            + "".join(look(230 + eyes[0], 170 + s * eyes[1], 5, "#e9e2c0", INKY) for s in (-1, 1)))


def turtle(skin, shell, seam, n=4, ridges=False, long_arm=1.0, head=1.0, marks=""):
    s, k = fur(skin), fur(shell)
    a = long_arm
    ribs = "".join(f"M{-84 + 164 / n * i:.0f} -26 L{-96 + 178 / n * i:.0f} -92 " for i in range(1, n))
    top = (line("M-112 -4 C-40 -22 40 -24 100 -4 M-108 -14 C-40 -52 40 -54 92 -20 M-90 -34 C-40 -78 30 -80 78 -40", 5, seam) if ridges
           else line("M-100 -14 L-84 -26 L-62 -20 L-44 -28 L-24 -21 L-4 -29 L16 -21 L36 -28 L56 -20 L80 -26 L100 -12 " + "".join(f"M{x} -24 V4 " for x in (-62, -24, 16, 56)) + ribs, 4, seam)
           + line("M-108 -6 C-92 -44 -56 -68 -10 -71 C44 -73 92 -54 100 -4", 4, seam))
    flip_ = shaded("ff", f"M52 -56 C{70 * a:.0f} -92 {66 * a:.0f} {-140 * a:.0f} {18 * a:.0f} {-166 * a:.0f} C{-4 * a:.0f} {-172 * a:.0f} {-20 * a:.0f} {-164 * a:.0f} {-22 * a:.0f} {-154 * a:.0f} C6 {-140 * a:.0f} 22 -104 12 -60Z", *s)
    shell_d = "M104 60 V0 C104 -46 62 -80 -8 -80 C-62 -76 -104 -44 -120 0 V60Z"
    return at(-10, 0, 0, at(230, 170, 0, shaded("neck", tube((84, 0, 20 * head), (128, 0, 25 * head), (152, 0, 13 * head)), *s, marks))
              + above(flip_ + shaded("rf", "M-70 -48 C-90 -70 -122 -84 -138 -76 C-138 -58 -118 -36 -92 -26Z", *s) + shaded("sh", shell_d, *k, top))
              + "".join(look(230 + 138, 170 + q * 15 * head, 4.5, "#2a2422", INKY) for q in (-1, 1)))


def star(n, long, short, skin, marks="", dot=None, rot=0, blunt=.5, extra=""):
    """Starfish with `n` arms reaching `long`, dipping to `short` between them."""
    pts = []
    for i in range(n):
        a, b = 2 * pi * i / n + rot, 2 * pi * (i + .5) / n + rot
        q = blunt * pi / n
        pts.append((long * .93 * cos(a - q * .5), long * .93 * sin(a - q * .5), long * 1.04 * cos(a), long * 1.04 * sin(a), long * .93 * cos(a + q * .5), long * .93 * sin(a + q * .5), short * cos(b), short * sin(b)))
    d = f"M{pts[-1][6]:.1f} {pts[-1][7]:.1f}" + "".join(f" L{a:.1f} {b:.1f} Q{c:.1f} {e:.1f} {f:.1f} {g:.1f} L{h:.1f} {j:.1f}" for a, b, c, e, f, g, h, j in pts) + "Z"
    rows = "".join(f'<circle cx="{long * f * cos(2 * pi * i / n + rot):.1f}" cy="{long * f * sin(2 * pi * i / n + rot):.1f}" r="{dot[1] * (1.2 - f * .6):.1f}" fill="{dot[0]}"/>' for i in range(n) for f in dot[2]) if dot else ""
    return at(224, 166, 0, extra + shaded("st", d, *fur(skin), marks) + rows)


def urchin(skin, spine, n, long, r=48, w=5, bands=None, inside="", spike_tip=1.0):
    out = ""
    for i in range(n):
        a = 2 * pi * i / n
        x, y = cos(a), sin(a)
        out += f'<path d="{tube((r * .6 * x, r * .6 * y, w), (r * 1.2 * x, r * 1.2 * y, w), (long * x, long * y, spike_tip))}" fill="{spine if i % 2 else mix(spine, "#1e120c", .2)}"/>'
        out += "".join(line(f"M{f * long * x - y * w * .7:.1f} {f * long * y + x * w * .7:.1f} L{f * long * x + y * w * .7:.1f} {f * long * y - x * w * .7:.1f}", 4, bands) for f in (.62, .8)) if bands else ""
    return at(224, 166, 0, out + shaded("ur", f"M{-r} 0 A{r} {r} 0 1 1 {r} 0 A{r} {r} 0 1 1 {-r} 0Z", *fur(skin), inside))


# ---- drifting and soft ----
def jelly(bell, arms, threads, w=84, h=88, n=10, long=130, marks="", arm=96, rim=None, scallop=8, over="", thick=11, na=4):
    b = "".join(f" q{-w / scallop:.1f} 12 {-2 * w / scallop:.1f} 0" for _ in range(scallop))
    d = f"M{-w} 0 C{-w * 1.04:.0f} {-h * 1.32:.0f} {w * 1.04:.0f} {-h * 1.32:.0f} {w} 0{b}Z"
    hang = "".join(line(f"M{-w * .88 + 1.76 * w * i / max(n - 1, 1):.0f} -2 q{9 if i % 2 else -9} {long * .25:.0f} 0 {long * .5:.0f} t{-4 if i % 2 else 5} {long * (.4 + i * 7 % 5 / 10):.0f}", 2.8, threads) for i in range(n))
    curl = "".join(line(f"M{-w * .34 + .68 * w * i / max(na - 1, 1):.0f} -4 q-12 {arm / 6:.0f} 0 {arm / 3:.0f} t0 {arm / 3:.0f} t0 {arm / 3:.0f}", thick * (1 if i % 2 else .8), arms if i % 2 else mix(arms, "#ffffff", .25)) for i in range(na))
    return at(224, 130, 0, hang + curl + shaded("bell", d, *fur(bell), marks) + (line(f"M{-w * .62:.0f} {-h * .52:.0f} C{-w * .5:.0f} {-h * .74:.0f} {-w * .34:.0f} {-h * .84:.0f} {-w * .16:.0f} {-h * .9:.0f}", 7, "#ffffff")).replace("<path", '<path opacity=".55"') + over)


def along(x, y, a, turns, length, w, f):
    """Point, heading and half width at fraction `f` of an octopus arm (the walk in _soft.arm)."""
    n = round(90 * f)
    for i in range(n):
        a += turns[min(i * len(turns) // 90, len(turns) - 1)] * length / 90
        x, y = x + cos(a) * length / 90, y + sin(a) * length / 90
    return x, y, a, w * (1 - f) ** .8 + 1.5


def octopus(skin, marks="", arms=None, sucker="#ffe6d2", eye_="#f0d890", on_arm=None):
    f = arms or skin
    far_, near = mix(f, "#1e120c", .22), f
    out = ""
    for x, a, t, l, w, c, q in (
            (178, 2.7, (-.004, -.016, -.03), 160, 13, far_, 0), (270, .44, (.004, .016, .03), 160, 13, far_, 0),
            (186, 2.35, (-.002, .014, .034), 150, 14, near, 1), (262, .79, (.002, -.014, -.034), 150, 14, near, -1),
            (200, 1.95, (.006, -.02, -.04), 140, 14, near, 1), (248, 1.19, (-.006, .02, .04), 140, 14, near, -1),
            (214, 1.66, (.006, .016, .04), 128, 13, near, 1), (234, 1.48, (-.006, -.016, -.04), 128, 13, near, -1)):
        out += soft.arm(x, 196, a, t, l, w, c, q, sucker) + ("".join(on_arm(*along(x, 196, a, t, l, w, f)) for f in (.36, .52, .68, .82)) if on_arm else "")
    return (out + shaded("head", "M166 206 C172 184 178 172 176 156 C156 126 160 66 224 58 C288 66 292 126 272 156 C270 172 276 184 282 206 C262 222 186 222 166 206Z", *fur(skin), marks)
            + "".join(f'<ellipse cx="{x}" cy="160" rx="13" ry="11" fill="{mix(skin, "#1e120c", .4)}"/><ellipse cx="{x}" cy="160" rx="9.500" ry="8" fill="{eye_}"/><rect x="{x - 7}" y="157.500" width="14" height="5" rx="2.500" fill="#17130d"/>' for x in (196, 252)))


def squid(skin, p=None, fins="round", marks="", arm=70, eye_=(296, 166, 12), iris="#e9ecec", tent=True, over="", belly=None, arm_c=None):
    """Squid and cuttlefish, arms to the right."""
    p = p or [(70, 170, 6), (112, 170, 26), (180, 169, 38), (250, 169, 40), (290, 170, 30), (322, 171, 26)]
    t, c = fur(skin), arm_c or skin
    if fins == "round":
        wing = "".join(shaded(f"wg{s}", f"M66 170 C70 {170 - s * 60} 130 {170 - s * 74} 172 {170 - s * 30} L160 170Z", *t) for s in (1, -1))
    elif fins == "ears":
        wing = "".join(at(204, 170 - s * 42, s * -12, f'<ellipse rx="42" ry="30" fill="{t[1 if s > 0 else 2]}"/>') for s in (1, -1))
    else:
        wing = edge("wa", p, 3, 38, 15, fur(mix(skin, "#ffffff", .3)), 1, .2, 0) + edge("wb", p, 3, 38, 15, fur(mix(skin, "#ffffff", .2)), -1, .2, 0)
    limbs = "".join(f'<path d="{tube((312, 171 + k * 5, 8), (312 + arm * .5, 171 + k * 10 + (4 if k % 2 else -4), 6), (312 + arm, 171 + k * 9, 1.5))}" fill="{mix(c, "#1e120c", .1 + .1 * (k % 2))}"/>' for k in (-3, 3, -2, 2, -1, 1, 0))
    long = "".join(line(f"M320 {171 + s * 6} C{350 + arm * .4:.0f} {171 + s * 30} {360 + arm:.0f} {171 + s * 10} {330 + arm * 1.7:.0f} {171 + s * 22}", 5, mix(c, "#1e120c", .12)) + f'<ellipse cx="{338 + arm * 1.7:.0f}" cy="{171 + s * 23}" rx="15" ry="7" fill="{c}"/>' for s in (1, -1)) if tent else ""
    return wing + long + limbs + trunk("body", p, t, belly, marks) + line("M258 134 q16 36 0 72", 3, mix(skin, "#1e120c", .4)) + look(*eye_, iris, INKY) + over


def slug(skin, rim, gill, marks="", horn="#ff8a1e", p=None, frill=0):
    """Sea slug with two feelers in front and a feathery gill behind."""
    p = p or [(64, 186, 6), (110, 180, 18), (180, 176, 30), (260, 176, 32), (330, 180, 25), (376, 186, 12)]
    d, inner = tube(*[(x, y, r + 7) for x, y, r in p]), tube(*p)
    skirt = "".join(f'<circle cx="{x}" cy="{side(p, x, 1) + 4:.0f}" r="{frill}" fill="{mix(rim, "#1e120c", .12 * (i % 2))}"/>' for i, x in enumerate(range(80, 372, 18))) if frill else ""
    return (skirt + "".join(line(f"M{x0} {y0} C{x0 + 4 * k} {y0 - 26} {x0 + 14 * k} {y0 - 34} {x0 + 17 * k} {y0 - 50}", 8, gill if k % 2 else mix(gill, "#ffffff", .35)) for x0, y0 in ((132, 158),) for k in (-2, 2, -1, 1, 0))
            + shaded("rim", d, *fur(rim)) + shaded("in", inner, *fur(skin), marks) + "".join(line(f"M{x} 160 q{b} -20 {b * .8:.0f} -38", 10, c) for x, b, c in ((326, 8, mix(horn, "#1e120c", .2)), (344, 12, horn))) + line("M374 194 l20 6 M378 188 l22 -2", 6, skin))


def snail(shell, foot, eye_x=352, foot_marks=""):
    return (shaded("foot", "M52 238 C100 214 260 206 330 204 C360 190 380 196 392 214 C398 232 384 248 360 250 C260 258 120 258 52 238Z", *fur(foot), foot_marks) + line(f"M{eye_x} 204 q10 -22 24 -34 M{eye_x + 20} 204 q14 -14 30 -20", 6, foot)
            + f'<circle cx="{eye_x + 24}" cy="169" r="5" fill="#17130d"/><circle cx="{eye_x + 51}" cy="183" r="5" fill="#17130d"/>' + shell)


# ---- shells and claws ----
def crab(skin, claw_c=None, leg_c=None, w=78, h=48, reach=78, thick=10, claw_s=1.0, marks="", spikes=0, n=4, claw_tip=None, bands=None, over="", paddles=False):
    c, g = fur(claw_c or skin), fur(leg_c or skin)
    half_ = ""
    for i in range(n):
        a = -.25 + i * .32
        kx, ky = w * .8 + reach * .62 * cos(a - .5), 8 + i * 6 + reach * .62 * sin(a - .5)
        fx, fy = w * .8 + reach * 1.12 * cos(a), 26 + i * 10 + reach * .8 * sin(a + .5)
        half_ += shaded(f"l{i}", tube((w * .55, 6 + i * 7, thick), (kx, ky, thick * .8), (fx, fy, 2)), *(far(g) if i % 2 else g), (line(f"M{kx - 12:.0f} {ky - 14:.0f} l10 28 M{(kx + fx) / 2 - 8:.0f} {(ky + fy) / 2 - 12:.0f} l14 22", 7, bands) if bands else ""))
        if paddles and i == n - 1:
            half_ += f'<ellipse cx="{fx:.0f}" cy="{fy:.0f}" rx="17" ry="10" transform="rotate(40 {fx:.0f} {fy:.0f})" fill="{g[1]}"/>'
    k = claw_s
    half_ += shaded("ar", tube((w * .6, -8, thick * 1.1), (w + 26, -34, thick), (w + 18, -62, thick * .9)), *c)
    tip = f'<path d="M-60 -90 H60 V-52 H-60Z" fill="{claw_tip}"/>' if claw_tip else ""
    half_ += at(w + 14, -62, -22, shaded("cl", "M-13 6 C-28 -20 -24 -52 -8 -76 C-2 -62 -4 -48 2 -34 C6 -48 14 -58 22 -66 C30 -40 26 -12 12 6Z", *c, tip), k)
    half_ += line(f"M{w * .2:.0f} {-h * .7:.0f} V{-h - 14}", 6, skin) + f'<circle cx="{w * .2:.0f}" cy="{-h - 17}" r="7" fill="#17131c"/><circle cx="{w * .2 + 2:.0f}" cy="{-h - 19}" r="2" fill="#fff"/>'
    prick = "".join(f'<path d="M{(w + 1) * cos(q) - 4 * sin(q):.1f} {h * sin(q) + 4 * cos(q):.1f} L{(w + 13) * cos(q):.1f} {(h + 13) * sin(q):.1f} L{(w + 1) * cos(q) + 4 * sin(q):.1f} {h * sin(q) - 4 * cos(q):.1f}Z" fill="{mix(skin, "#1e120c", .2)}"/>' for q in (pi + pi * (i + .5) / spikes for i in range(spikes))) if spikes else ""
    return at(224, 180, 0, mirror(half_, "-1 1") + prick + shaded("cp", f"M{-w} -4 C{-w * .8:.0f} {-h * 1.25:.0f} {w * .8:.0f} {-h * 1.25:.0f} {w} -4 C{w * .8:.0f} {h * 1.2:.0f} {-w * .8:.0f} {h * 1.2:.0f} {-w} -4Z", *fur(skin), marks) + line(f"M-14 {h * .42:.0f} q14 8 28 0", 3.4, mix(skin, "#1e120c", .5)) + over)


def shrimp(skin, legs_c=None, marks="", feelers="#ffffff", tail=None, claws="", over="", humped=0):
    p = [(74, 226, 9), (104, 192, 17), (150, 164 - humped, 26), (214, 156 - humped, 32), (276, 164, 31), (324, 174, 18), (350, 178, 7)]
    c = legs_c or skin
    swim_ = "".join(line(f"M{x} {side(p, x, 1) - 6:.0f} q-4 14 -14 22", 6, c) for x in (116, 142, 168, 196))
    walk = "".join(line(f"M{x} {side(p, x, 1) - 8:.0f} l{16 - i * 4} 30 l{-10 - i * 4} 34", 4.6, mix(c, "#1e120c", .15 * (i % 2))) for i, x in enumerate((230, 246, 262, 278, 292)))
    tail_ = "".join(at(78, 226, r, f'<path d="M0 -7 C20 -16 44 -14 52 -2 C44 10 20 14 0 7Z" fill="{mix(tail or skin, "#1e120c", .14 * i)}"/>') for i, r in enumerate((150, 126, 104)))
    return (line("M340 170 C380 120 430 110 470 126 M342 172 C390 150 440 160 476 190 M336 180 C300 250 210 290 130 284", 3, feelers) + tail_ + swim_ + walk + claws + trunk("body", p, fur(skin), None, marks) + line("M330 162 L372 150", 5, skin)
            + '<circle cx="322" cy="160" r="8" fill="#17131c"/><circle cx="325" cy="157" r="2.500" fill="#fff"/>' + over)


# ---- whales and dolphins ----
def whale(skin, belly="#e8edef", p=None, d=(214, 40, 40, 22), marks="", eye_=(352, 164, 4.5), mouth="M402 176 C388 186 370 186 356 178", pect=(292, 48, 30), pect_c=None, low=.95, deep=.5, over="", s=.95):
    p = p or [(64, 172, 7), (112, 170, 20), (182, 167, 36), (254, 166, 42), (318, 168, 36), (362, 172, 24), (388, 175, 14)]
    t, dark = fur(skin), mix(skin, "#0e0f12", .5)
    return (fluke(p[0][0] + 4, p[0][1], 8, s, t) + (fin("d", d[0], side(p, d[0]) + 5, 0, d[2], d[1], d[3], t) if d else "") + fan("pf", pect[0] + 18, side(p, pect[0], 1) - 8, 80, pect[1] * .8, pect[2], far(fur(pect_c or skin)), 0)
            + trunk("body", p, t, belly, marks, low=low, deep=deep) + fan("p", pect[0], side(p, pect[0], 1) - 14, 124, pect[1], pect[2], fur(pect_c or skin), 0) + line(mouth, 3, dark) + look(*eye_, "#1c1614", dark) + over)


def beak(skin, x=378, y=174):
    return shaded("beak", f"M{x} {y - 10} C{x + 20} {y - 10} {x + 44} {y - 5} {x + 58} {y} C{x + 60} {y + 8} {x + 40} {y + 11} {x} {y + 14}Z", *fur(skin), line(f"M{x + 58} {y + 2} L{x - 8} {y + 5}", 3, mix(skin, "#0e0f12", .5)))


# ---- seahorses ----
def seahorse(skin, bands=None, snout=1.0, belly_=1.0, knobs=0, marks="", crest_=(10, 16), band_n=9, over="", extra="", dark=None):
    p = [(262, 266, 5), (242, 284, 6), (222, 268, 7), (228, 240, 10), (246, 210, 16), (242, 168, 30 * belly_), (218, 128, 27), (212, 94, 20), (232, 66, 22)]
    s, t, dk = smooth(p), fur(skin), dark or mix(skin, "#1e120c", .32)
    ridge = line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} L{x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in s[8:66:4]), 2.6, dk)
    band = rings(p, 6, 2, bands, 2, 66) if bands else ""
    bumps = "".join(f'<circle cx="{x + k * nx * r:.1f}" cy="{y + k * ny * r:.1f}" r="{knobs}" fill="{dk}"/>' for x, y, r, nx, ny in s[14:74:6] for k in (-1, 1)) if knobs else ""
    e = 274 + 50 * snout
    return (extra + fan("d", 210, 176, 172, 42, 48, fur(mix(skin, "#ffffff", .35)), 5) + bumps + shaded("body", tube(*p), *t, ridge + band + marks)
            + shaded("head", f"M206 70 C204 44 226 32 246 38 C262 44 268 54 276 62 L{e:.0f} 74 C{e + 9:.0f} 74 {e + 10:.0f} 90 {e - 2:.0f} 91 L270 88 C256 98 236 100 222 94 C212 88 208 80 206 70Z", *t, marks)
            + line(f"M226 40 l-5 {-crest_[0]} M234 37 l1 {-crest_[1]} M243 38 l7 {-crest_[0]}", 6, dk) + fan("p", 218, 92, 160, 22, 22, fur(mix(skin, "#ffffff", .35)), 3) + look(246, 62, 8, "#f7f0d9", INKY) + over)


def leaves(rows, colour):
    """Leafy skin flaps: (x, y, direction, size)."""
    return "".join(at(x, y, r, f'<path d="M0 -3 C14 -12 30 -14 44 -4 C34 -2 40 6 50 10 C34 16 14 10 0 3Z" fill="{colour if i % 2 else mix(colour, "#1e120c", .16)}"/>', s) for i, (x, y, r, s) in enumerate(rows))


M_ = [(84, 170, 6), (128, 170, 17), (192, 169, 35), (258, 168, 43), (318, 169, 35), (366, 171, 20), (396, 173, 7)]
THIN = [(74, 170, 6), (122, 170, 13), (192, 169, 24), (262, 169, 28), (326, 170, 23), (370, 171, 14), (402, 172, 6)]
LONG = [(60, 170, 6), (110, 170, 13), (186, 169, 23), (264, 169, 26), (330, 170, 21), (380, 172, 12), (418, 175, 5)]
TALL = [(88, 170, 6), (124, 170, 20), (184, 169, 52), (250, 168, 66), (312, 169, 56), (356, 175, 36), (386, 182, 14)]
EEL = [(18, 186, 4), (62, 160, 13), (120, 168, 20), (186, 190, 23), (252, 182, 24), (314, 160, 25), (362, 156, 22), (396, 162, 11)]
wavy = lambda y, c, w=3.4, x0=110, x1=330: line(f"M{x0} {y} " + " ".join("q6 -9 12 0 t12 0" for _ in range((x1 - x0) // 24)), w, c)  # noqa: E731
RAY_SPOTS = [(60, -30, 6), (34, -54, 7), (6, -78, 7), (-20, -60, 7), (30, -20, 6), (4, -40, 7), (-28, -30, 7), (-54, -48, 6), (-56, -18, 6), (-2, -12, 6), (-80, -14, 5), (76, -10, 4)]

SEA = {
    # sea reptiles
    "Loggerhead turtle": ("swim", 1, turtle("#d9b878", "#a8623a", "#7a3f22", 5, head=1.18)),
    "Olive ridley turtle": ("swim", .7, turtle("#9aa088", "#6d7548", "#4a5230", 6)),
    "Kemp's ridley turtle": ("swim", .65, turtle("#c8ccc0", "#7f8a7c", "#5a655a", 5)),
    "Flatback turtle": ("swim", .95, turtle("#d8d4b8", "#a3a88c", "#7b8068", 4)),
    "Leatherback turtle": ("swim", 2, turtle("#35404c", "#2b3642", "#5b6b7a", ridges=True, long_arm=1.16, marks=spots([(110, -10, 3), (124, 8, 3), (136, -6, 2.5), (118, -16, 2.5)], "#dfe6ea"))),
    "Banded sea krait": ("swim", 1.2, eel("#a9bccb", SNAKE, rings(SNAKE, 5, 2, "#20242e", 2, 66) + '<path d="M340 140 H372 V200 H340Z" fill="#20242e"/><path d="M380 150 H410 V190 H380Z" fill="#f2d04c"/>', eye=(374, 167, 4), mouth="M398 175 q-10 4 -20 1", over=line("M400 172 h16 M416 172 l8 -5 M416 172 l8 5", 2, "#7a2f3a"))),
    "Yellow-bellied sea snake": ("swim", .75, eel("#23242b", SNAKE, '<path d="M0 0" />' + spots([(38, 148, 4), (48, 160, 4), (60, 156, 4), (54, 170, 4)], "#23242b"), "#f7d23c", eye=(374, 167, 4), mouth="M398 175 q-10 4 -20 1")),
    "Annulated sea snake": ("swim", 1.5, eel("#d9c98a", SNAKE, rings(SNAKE, 6, 2, "#4a5a48", 2, 74, 1.1, -.4), "#f2ead0", eye=(376, 167, 4), mouth="M398 175 q-10 4 -20 1")),
    "Marine iguana": ("swim", 1.3, limb("a2", [(286, 186), (300, 214), (322, 226)], 13, fur("#33363a")) + limb("b2", [(196, 184), (206, 214), (226, 228)], 14, fur("#33363a")) + (crest(q := [(14, 176, 3), (74, 168, 9), (140, 166, 18), (206, 166, 28), (276, 166, 30), (330, 158, 24), (364, 150, 24), (392, 154, 15)], lambda t: 8 + 12 * t, 4, "#6d6a62", 4, 62, 2)
                                 + trunk("body", q, fur("#4a4d50"), "#6f6d66", dots(q, 5, 5, "#7a5a4a", .5, 10, 60) + dots(q, 5, 4, "#5f7a6a", .1, 12, 60))) + limb("a1", [(270, 188), (276, 222), (300, 238)], 14, fur("#4a4d50")) + limb("b1", [(178, 184), (180, 220), (202, 238)], 15, fur("#4a4d50"))
                      + spots([(352, 132, 4), (364, 130, 4), (376, 133, 4), (388, 140, 3.5)], "#cfcabc") + line("M404 160 C388 168 370 168 356 162", 3, "#1d1f22") + look(368, 146, 5, "#c8783c", INKY)),
    "Saltwater crocodile": ("swim", 5, limb("a2", [(284, 190), (298, 212), (316, 222)], 13, far(fur("#6d7348"))) + limb("b2", [(164, 186), (176, 210), (194, 222)], 14, far(fur("#6d7348"))) + (scutes(q := [(-40, 176, 3), (30, 170, 11), (100, 170, 21), (176, 168, 32), (248, 168, 34), (306, 168, 26), (346, 164, 22), (384, 172, 13), (448, 176, 9)], 6, 56, 3, 9, 7, "#4f5534")
                            + trunk("body", q, fur("#6d7348"), "#e2dcb4", dots(q, 6, 5, "#4a5030", .55, 8, 60) + dots(q, 6, 5, "#4a5030", .1, 10, 58))) + limb("a1", [(266, 190), (270, 220), (290, 234)], 14, fur("#6d7348")) + limb("b1", [(146, 186), (150, 218), (170, 234)], 15, fur("#6d7348"))
                            + line("M456 178 C420 186 380 184 344 172", 3, "#33381f") + "".join(at(x, y, 180, '<path d="M-3 0 L0 -8 L3 0Z" fill="#fbf8ea"/>') for x, y in ((444, 179), (430, 181), (416, 182), (402, 182), (388, 181))) + look(348, 148, 6, "#e8c84c", INKY, True) + '<ellipse cx="448" cy="169" rx="5" ry="3" fill="#33381f"/>'),
    # rays and their cousins
    "Cownose ray": ("swim", 1.4, ray("#8a6d4c", "wings", 150, eyes=(74, 22), w=5, under=shaded("nose", "M80 -24 C104 -30 116 -14 106 0 C116 14 104 30 80 24Z", *fur("#8a6d4c")))),
    "Bluespotted ribbontail ray": ("swim", .7, ray("#c9a04c", "round", 120, spots(RAY_SPOTS, "#3f9cf0"), (62, 22), 9, tail_marks='<path d="M-240 -2 L-60 -6 V-2 L-240 4Z M-240 6 L-60 3 V7 L-240 10Z" fill="#3f9cf0"/>')),
    "Southern stingray": ("swim", 2, ray("#7d7a62", "diamond", 170, line("M-90 -4 C-60 -40 -20 -80 12 -104", 3, "#5f5c48"), (62, 20), 7)),
    "Leopard whipray": ("swim", 4, ray("#d9b97c", "diamond", 260, "".join(f'<circle cx="{x}" cy="{y}" r="{r + 2}" fill="none" stroke="#5a3a1e" stroke-width="3.500"/>' for x, y, r in RAY_SPOTS), (66, 20), 6, tail_marks="".join(f'<path d="M{x} -30 h9 v60 h-9Z" fill="#5a3a1e"/>' for x in range(-350, -90, 22)))),
    "Marbled electric ray": ("swim", .6, ray("#a57a4c", "round", 80, spots([(x, y, r + 3) for x, y, r in RAY_SPOTS], "#6b4a2a") + spots([(20, -34, 4), (-10, -56, 4), (-42, -34, 4), (48, -44, 4)], "#d9b88a"), (60, 16), 17, fins=True)),
    "Thornback ray": ("swim", .9, ray("#a08a62", "kite", 110, spots(RAY_SPOTS, "#6b5836") + line("M20 -60 l6 -9 M-6 -84 l6 -9 M-34 -56 l6 -9 M44 -34 l6 -9 M-50 -28 l6 -9", 4, "#f2ead0"), (62, 16), 10, fins=True, tail_marks=line("M-200 0 h110", 5, "#6b5836"))),
    "Spiny butterfly ray": ("swim", 1.5, ray("#9a7f5c", "butterfly", 34, spots([(10, -40, 7), (-20, -70, 8), (-34, -40, 7), (-14, -112, 6), (30, -16, 6), (-44, -12, 6)], "#7a6244") + spots([(0, -22, 4), (-30, -96, 4), (-8, -58, 4)], "#c9b28c"), (46, 14), 4)),
    "Spinetail devil ray": ("swim", 3.5, ray("#2c3f66", "wings", 200, '<path d="M60 -40 C40 -30 20 -26 6 -30 C20 -44 40 -52 56 -52Z" fill="#dfe6ee"/>', (84, 27), 4, under="".join(shaded(f"hn{s}", f"M84 {s * 12} C100 {s * 14} 124 {s * 20} 132 {s * 34} C116 {s * 36} 96 {s * 34} 80 {s * 28}Z", *fur("#2c3f66")) for s in (1, -1)))),
    "Largetooth sawfish": ("swim", 5, (saw := lambda body_, skin, nose_, marks="", tl=60: caudal("t", 40, 170, 0, tl, 40, 30, .6, fur(skin), 0) + at(0, 170, 0, mirror(shaded("pc", "M330 -14 C310 -34 270 -66 236 -72 C232 -50 236 -30 246 -10Z", *fur(skin)) + shaded("pv", "M190 -12 C176 -32 156 -44 138 -44 C138 -28 146 -14 158 -6Z", *fur(skin)))) + nose_ + shaded("body", tube(*body_), *fur(skin), marks) + "".join(fin(f"dd{i}", x, 172, 0, 34, 26, 26, fur(mix(skin, "#1e120c", .16))) for i, x in enumerate((176, 104))))(
        [(36, 170, 5), (90, 170, 13), (170, 170, 27), (260, 170, 34), (330, 170, 26), (356, 170, 14)], "#a08f62", "".join(f'<path d="M{x} 162 l6 -16 l5 16Z M{x} 178 l6 16 l5 -16Z" fill="#f2ead0"/>' for x in range(362, 478, 13)) + shaded("saw", tube((340, 170, 13), (420, 170, 11), (486, 170, 8)), *fur("#a08f62"))) + look(330, 152, 4, "#e9e2c0", INKY) + look(330, 188, 4, "#e9e2c0", INKY)),
    "Bowmouth guitarfish": ("swim", 2.5, saw([(36, 170, 6), (90, 170, 16), (170, 170, 32), (254, 170, 44), (330, 170, 48), (366, 170, 40)], "#7f8c94", "", spots([(200, 150, 4), (230, 142, 4), (260, 150, 4), (210, 190, 4), (240, 198, 4), (270, 190, 4), (170, 156, 4), (170, 186, 4), (140, 160, 3), (140, 182, 3)], "#eef2f4") + line("M282 170 H350 M300 148 h40 M300 192 h40", 6, "#59656d"), 66) + look(352, 140, 5, "#e9e2c0", INKY) + look(352, 200, 5, "#e9e2c0", INKY)),
    # marlins, tunas, mackerels and other open-water fish
    "Blue marlin": ("swim", 4, billfish("#234f9e", marks="".join(bar(x, 7, "#5f9ad9", 5, 120, 178) for x in range(120, 340, 24)))),
    "Black marlin": ("swim", 4.2, billfish("#2c3a4c", d=44, bill=92)),
    "White marlin": ("swim", 2.5, billfish("#2f6f8c", d=66, bill=110, marks=spots([(180, 156, 3), (210, 150, 3), (240, 154, 3), (270, 148, 3)], "#9fd0dc"))),
    "Striped marlin": ("swim", 3, billfish("#1f3f7a", d=76, bill=108, marks="".join(bar(x, 9, "#7fc0f0", 5, 110, 220) for x in range(112, 340, 21)))),
    "Swordfish": ("swim", 3.5, billfish("#5a5560", "#d9d4d2", d=72, bill=150, long_fin=False)),
    "Yellowfin tuna": ("swim", 1.8, swift("#24456e", d1=(280, 24, 44, 20), d2=(208, 66, 20, 40), anal=(204, 64, 20, 40), finlets="#ffd21e", tail=(56, 72, .2), marks='<path d="M80 164 C160 158 260 150 380 158 L380 166 C260 160 160 168 80 174Z" fill="#f2c83c"/>', over="")),
    "Skipjack tuna": ("swim", .8, swift("#33477a", finlets="#5a6a94", tail=(48, 60, .22), marks=line("M150 186 C210 182 280 182 340 184 M150 194 C210 192 280 193 336 194 M160 202 C220 204 270 205 320 202", 5, "#3a4460"))),
    "Albacore": ("swim", 1.1, swift("#34506e", finlets="#8fa0ac", tail=(48, 60, .22), pect=(304, 176, 118, 18), eye=(356, 160, 8))),
    "Atlantic mackerel": ("swim", .4, swift("#2f8a7c", p=THIN, d1=(270, 26, 40, 20), d2=(180, 18, 24, 12), anal=(178, 18, 22, 12), finlets="#3f8f86", tail=(46, 44, .3), marks="".join(line(f"M{x} 138 q8 9 0 17 q-8 8 1 16", 5, "#123a3a") for x in range(108, 330, 14)), low=.8, deep=.7)),
    "Indian mackerel": ("swim", .25, swift("#4f9a94", p=M_, d1=(262, 28, 38, 20), finlets="#d9b83c", fins="#d9b83c", tail=(46, 50, .35), marks=stripe(M_, .55, 4, "#d9b03c") + stripe(M_, .28, 3.4, "#d9b03c") + '<circle cx="306" cy="188" r="6" fill="#23303a"/>' + spots([(200, 146, 3.5), (220, 142, 3.5), (240, 140, 3.5), (260, 140, 3.5), (280, 142, 3.5)], "#1f4a4c"))),
    "Spanish mackerel": ("swim", .8, swift("#3f7a9a", p=LONG, d1=(270, 26, 60, 16), d2=(196, 28, 24, 22), finlets="#6f94a4", tail=(48, 60, .2), marks="".join(dots(LONG, 5, 4.6, "#d9a83c", o, 10 + i * 2, 50) for i, o in enumerate((.3, -.1, -.45))), low=.95, eye=(376, 166, 6))),
    "Wahoo": ("swim", 1.7, swift("#1f5f8c", p=LONG, d1=(268, 24, 110, 10), d2=(170, 22, 22, 18), anal=(166, 22, 22, 18), finlets="#4f86a8", tail=(44, 50, .5), marks="".join(bar(x, 6, "#12344f", 6, 120, 196) for x in range(100, 350, 17)), eye=(374, 166, 6))),
    "Mahi-mahi": ("swim", 1.2, swift("#2f9a86", "#f4d83c", [(66, 172, 6), (112, 172, 13), (180, 171, 26), (254, 169, 37), (320, 166, 44), (360, 168, 40), (384, 178, 22)], (62, 62, .2), None, None, (180, 18, 60, 14), under=edge("dl", [(66, 172, 6), (112, 172, 13), (180, 171, 26), (254, 169, 37), (320, 166, 44), (360, 168, 40), (384, 178, 22)], 10, 54, 30, fur("#2f6fd0"), 1, .4, 4), fins="#c8c83c",
                                       marks=spots([(150, 180, 3), (180, 176, 3), (210, 184, 3), (240, 176, 3), (270, 188, 3), (300, 178, 3), (260, 162, 3), (220, 164, 3)], "#2f6fd0"), eye=(360, 164, 7), mouth="M398 186 q-12 8 -26 4", pect=(318, 186, 46, 20))),
    "Great barracuda": ("swim", 1.3, swift("#7f949c", p=LONG, d1=(270, 24, 26, 18), d2=(156, 26, 28, 18), anal=(152, 24, 28, 18), tail=(50, 50, .55), marks="".join(bar(x, 7, "#5a6c74", 8, 140, 172) for x in range(120, 340, 20)) + spots([(130, 180, 5), (160, 184, 5), (210, 186, 4)], "#23282c"), eye=(368, 165, 7),
                                                 mouth="M424 180 C400 188 380 186 362 180", over='<path d="M414 182 l-3 7 -4 -6 -3 8 -4 -8 -3 8 -4 -8" fill="#fff"/>')),
    "Giant trevally": ("swim", 1.2, swift("#8f9ca4", p=TALL, d1=(290, 24, 40, 18), d2=(214, 40, 34, 34), anal=(210, 40, 34, 34), tail=(58, 66, .2), marks=line("M330 124 C340 150 340 190 328 214", 3.4, "#5f6c74"), eye=(344, 160, 9), pect=(304, 182, 70, 20), mouth="M392 190 q-14 8 -34 2")),
    "Bluefin trevally": ("swim", .7, swift("#6fa0b0", "#e4ecd8", TALL, (58, 64, .2), (290, 24, 40, 18), (214, 42, 34, 34), (210, 42, 34, 34), fins="#1f78e0", marks=spots([(170, 150, 3), (200, 136, 3), (230, 146, 3), (260, 130, 3), (290, 144, 3), (250, 162, 3), (210, 168, 3), (300, 164, 3)], "#23404f"), eye=(344, 160, 9), pect=(304, 182, 70, 20), mouth="M392 190 q-14 8 -34 2")),
    "Rainbow runner": ("swim", .9, swift("#2f6fa8", p=THIN, d1=(280, 14, 40, 10), d2=(196, 26, 60, 20), fins="#d9c83c", tail=(58, 60, .2), marks=stripe(THIN, .35, 5, "#7fd0f0") + stripe(THIN, .05, 6, "#f0d83c") + stripe(THIN, -.25, 5, "#7fd0f0"))),
    "European sardine": ("swim", .2, swift("#3f7f9a", p=THIN, d1=(230, 28, 30, 20), d2=None, anal=(128, 10, 34, 8), tail=(48, 44, .25), marks=spots([(x, 166, 4) for x in range(140, 340, 24)], "#23485a") + stripe(THIN, .3, 4, "#e0c86a"))),
    "Anchovy": ("swim", .15, swift("#4f9490", p=[(74, 170, 5), (122, 170, 10), (192, 169, 17), (262, 169, 20), (326, 170, 18), (366, 170, 14), (392, 168, 7)], d1=(236, 24, 28, 18), d2=None, anal=(160, 14, 34, 10), tail=(44, 40, .25), marks='<path d="M70 168 L380 166 L380 174 L70 174Z" fill="#e8f2f4"/>', eye=(372, 166, 7), mouth="M388 174 C372 184 352 184 336 178", pect=(312, 182, 32, 12))),
    "Atlantic herring": ("swim", .3, swift("#34648c", p=M_, d1=(232, 30, 32, 20), d2=None, anal=(140, 12, 40, 8), tail=(54, 52, .22), marks="".join(dots(M_, 4, 2.4, "#c3d4de", o, 10 + i * 2, 50) for i, o in enumerate((0, -.3, -.6))), eye=(356, 164, 8))),
    "Milkfish": ("swim", .9, swift("#8fa8a4", p=M_, d1=(228, 40, 32, 26), d2=None, anal=(130, 14, 20, 12), tail=(74, 74, .14), marks="".join(dots(M_, 4, 2.4, "#d9e6e4", o, 10 + i * 2, 50) for i, o in enumerate((.4, 0, -.4))), eye=(356, 164, 9))),
    "Atlantic tarpon": ("swim", 1.8, swift("#5f7f86", "#f0f3f2", M_, (66, 72, .22), (214, 42, 30, 30), None, (150, 30, 40, 26), marks="".join(line("M" + " M".join(f"{x + nx * w * o - 5:.0f} {y + ny * w * o - 8:.0f} q-9 8 0 16" for x, y, w, nx, ny in smooth(M_)[10 + i % 2 * 2:46:4]), 2.6, "#a9bcc0") for i, o in enumerate((.5, .1, -.3))), eye=(358, 162, 9), mouth="M404 164 C396 182 382 188 366 186")),
    "Flying fish": ("swim", .3, swift("#2f5f9a", p=THIN, d1=(150, 22, 30, 14), d2=None, anal=(144, 14, 24, 10), tail=(46, 44, .3), pect=None, pelvic=False, eye=(366, 164, 8), under=shaded("wf", "M312 168 C300 110 250 58 180 40 C178 84 220 140 270 172Z", *far(fur("#8fb4d9")), line("M300 160 L190 52 M290 164 L196 84 M280 168 L212 116", 2.4, "#5f86b0")),
                                         over=shaded("wn", "M318 176 C290 130 220 92 132 92 C146 134 210 172 286 186Z", *fur("#a9c8e4"), line("M306 172 L146 98 M298 176 L166 122 M290 180 L194 146", 2.6, "#6f94bc")) + shaded("wv", "M186 184 C166 200 140 224 112 230 C118 208 136 190 164 180Z", *fur("#a9c8e4")))),
    "Needlefish": ("swim", .9, swift("#3f8a8c", p=(q := [(40, 170, 4), (90, 170, 8), (170, 169, 13), (260, 169, 15), (330, 169, 13), (366, 170, 7), (470, 172, 2)]), d1=(94, 18, 40, 12), d2=None, anal=(90, 18, 40, 12), tail=(34, 34, .5), eye=(342, 166, 6), mouth="M466 173 L356 174", pect=(306, 176, 26, 10), pelvic=False)),
    "Pilotfish": ("swim", .4, swift("#a9bccb", p=THIN, d1=(200, 22, 90, 14), d2=None, anal=(170, 18, 50, 14), tail=(46, 44, .4), fins="#3a4a66", marks="".join(bar(x, 20, "#2a3550", 5) for x in (108, 152, 198, 244, 290, 336)))),
    "Remora": ("swim", .6, swift("#6a6f74", "#8a8f94", THIN, (40, 34, .75), (150, 22, 80, 12), None, (150, 22, 76, 12), over=shaded("disc", tube((300, 143, 6), (340, 146, 9), (384, 156, 6)), *fur("#8f959a"), "".join(line(f"M{x} 130 l-4 40", 3, "#4a4f54") for x in range(300, 390, 9))), marks=stripe(THIN, 0, 6, "#3f4448"), eye=(368, 172, 5), mouth="M408 168 C398 180 386 182 374 182")),
    "Ocean sunfish": ("swim", 2, fin("d", 214, 96, -4, 60, 96, 30, fur("#8d979c")) + fin("a", 214, 246, 4, 60, 92, 30, fur("#8d979c"), True) + shaded("clavus", "M160 92 C124 110 112 140 116 172 C112 204 124 234 160 250 L196 240 V100Z", *fur("#7a848a"), line("M126 130 h50 M120 170 h50 M126 212 h50", 4, "#657076"))
                      + shaded("body", "M168 92 C240 60 340 88 376 156 C382 164 380 180 374 186 C340 256 240 282 168 250 C150 200 150 140 168 92Z", *fur("#a3adb2"), spots([(220, 120, 7), (250, 104, 6), (280, 124, 7), (240, 150, 6), (210, 170, 7), (290, 220, 6), (250, 226, 7)], "#c3cbcf")) + fan("p", 262, 178, 180, 42, 34, fur("#8d979c"), 3) + line("M292 160 q-10 18 0 34", 4, "#657076") + line("M380 170 h-14", 5, "#59636a") + look(332, 150, 8, "#e9ecec", INKY)),
    "Opah": ("swim", 1.2, swift("#7a86b8", "#e8a79a", [(96, 170, 8), (128, 170, 36), (184, 170, 80), (246, 170, 94), (308, 171, 78), (350, 175, 46), (382, 180, 14)], (48, 56, .4), (276, 50, 44, 40), (196, 16, 90, 12), (196, 16, 90, 12), fins="#e0402c", marks=spots([(150, 150, 6), (176, 110, 6), (210, 90, 6), (190, 150, 6), (230, 126, 6), (260, 96, 6), (270, 150, 6), (300, 116, 6), (230, 180, 6), (190, 200, 6), (250, 220, 6), (290, 200, 6), (150, 188, 6), (210, 240, 6)], "#f4f2f4"), eye=(338, 160, 11), iris="#f0c83c", pect=(300, 182, 52, 24), pelvic=False)),
    "European seabass": ("swim", .7, swift("#8a969a", p=M_, d1=(276, 32, 60, 20), d2=(196, 28, 44, 20), anal=(186, 24, 32, 18), tail=(54, 48, .55), marks=stripe(M_, .15, 3, "#5f6a6e"), mouth="M404 178 C390 188 374 190 360 186")),
    "Gilt-head bream": ("swim", .5, swift("#9aa4a6", p=TALL, d1=(256, 24, 130, 16), d2=None, anal=(200, 20, 50, 14), tail=(54, 54, .4), marks='<path d="M318 120 C330 130 336 146 334 160 C322 156 314 140 318 120Z" fill="#33383c"/>' + line("M350 140 q12 8 18 18", 8, "#e8c03c") + "".join(stripe(TALL, o, 2.2, "#7f8a8c") for o in (.5, .2, -.1)), eye=(346, 164, 8), mouth="M392 190 q-14 6 -26 2")),
    "Goliath grouper": ("swim", 2, reef("#a8905c", [(96, 172, 16), (142, 171, 34), (204, 169, 56), (266, 168, 66), (322, 171, 60), (362, 178, 42), (386, 188, 20)], (50, 38, 1.08), d=(8, 48, 22), a=(8, 26, 22), eye=(352, 158, 6), iris="#e8c84c", spiny=True, marks=bar(140, 22, "#8a7344", 8) + bar(200, 24, "#8a7344", 8) + bar(262, 24, "#8a7344", 8) + spots([(170, 150, 4), (230, 140, 4), (290, 150, 4), (320, 140, 4), (180, 180, 4), (240, 180, 4), (300, 180, 4), (330, 170, 4), (346, 190, 4), (150, 164, 4)], "#5a4726"), lip="M404 192 C388 204 366 206 346 198")),
    # the deep sea
    "Viperfish": ("swim", .3, swift("#3a4a5c", None, LONG, (34, 32, .4), (326, 74, 10, 40), (118, 18, 24, 12), (112, 18, 24, 12), marks=spots([(x, 186 - abs(260 - x) / 16, 3) for x in range(100, 350, 16)], "#7fe8f0"), eye=(370, 160, 9), mouth="M416 172 C400 176 380 174 366 170",
                                       over=shaded("jaw", "M352 184 C378 184 404 188 424 176 L428 184 C406 202 372 200 350 192Z", *fur("#2e3b4a")) + "".join(f'<path d="M{x} {y} q{b} {-h * .5} {b * .2:.0f} {-h}l5 1 q4 {h * .5} 1 {h}Z" fill="#eef4f4"/>' for x, y, b, h in ((416, 182, 6, 40), (402, 188, 5, 28), (388, 190, 4, 22), (374, 190, 4, 16))) + fangs([(410, 172, 24), (396, 174, 16), (382, 173, 14)], w=3))),
    "Fangtooth": ("swim", .16, reef("#4a3a34", [(118, 172, 11), (152, 171, 28), (204, 169, 52), (262, 168, 66), (318, 170, 62), (356, 176, 48), (382, 182, 30)], (40, 36, .7), d=(16, 40, 20), a=(8, 18, 16), eye=(336, 134, 7), iris="#c8d4d8", pect=(270, 190, 32, 24), marks=line("M300 118 C290 160 292 210 306 232 M330 150 q14 -6 30 0", 4, "#33261f"), lip="M392 200 h-4",
                                    over='<path d="M408 160 C384 162 352 174 334 196 C352 220 384 222 402 212 C396 196 398 176 408 160Z" fill="#1d1214"/>' + fangs([(398, 162, 30), (384, 166, 22), (368, 172, 18), (354, 180, 12)], w=5) + "".join(f'<path d="M{x - 5} {y} L{x} {y - h} L{x + 5} {y}Z" fill="#f6f3ea"/>' for x, y, h in ((394, 214, 30), (378, 217, 22), (362, 214, 16)))),),
    "Gulper eel": ("swim", .75, shaded("tail", tube((-60, 210, 1.5), (0, 186, 4), (70, 196, 7), (150, 178, 12), (230, 170, 20), (290, 164, 24)), *fur("#2f2c38")) + '<circle cx="-60" cy="210" r="6" fill="#f07a9a"/>' + shaded("pouch", "M250 170 C270 240 350 262 420 226 C424 218 420 210 412 210 L300 160Z", *fur("#3f3a4a"), line("M290 190 q30 30 90 32 M280 206 q34 34 90 34", 3, "#2a2632"))
                   + '<path d="M284 166 C320 150 380 146 416 154 L414 212 C370 214 320 200 284 166Z" fill="#5a2c3c"/>' + shaded("top", "M230 150 C290 132 370 130 420 142 C430 148 428 158 416 158 C370 152 320 156 282 172 L240 186Z", *fur("#2f2c38")) + look(402, 142, 4, "#e9ecec", INKY)),
    "Barreleye": ("swim", .15, reef("#4a4038", OVAL, (44, 36, .7), d=(12, 24, 22), a=(8, 20, 18), pect=(280, 190, 50, 34), eye=(368, 178, 3), iris="#17130d", marks='<path d="M300 90 C330 96 372 120 396 162 L330 176 C306 160 296 130 300 90Z" fill="#8fd0dc" fill-opacity=".85"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="17" fill="#2f8f4c"/><ellipse cx="{x}" cy="{y - 8}" rx="8" ry="6" fill="#a8f07a"/>' for x, y in ((322, 146), (346, 154))))),
    "Marine hatchetfish": ("swim", .08, caudal("t", 128, 144, 0, 44, 32, 32, .4, fur("#8f9ca8"), 3) + fin("d", 230, 112, 0, 34, 28, 16, fur("#8f9ca8")) + shaded("body", "M118 140 C160 130 190 112 240 108 C290 104 336 116 356 144 C362 160 350 176 336 186 C320 226 276 254 236 250 C206 244 190 206 176 172 C158 158 136 152 118 150Z", *fur("#b9c6d2"), '<path d="M100 100 H370 V136 C300 126 200 140 100 150Z" fill="#3f4c5c"/>' + spots([(196, 206, 5), (208, 222, 5), (222, 234, 5), (238, 240, 5), (256, 240, 5), (274, 234, 5), (290, 224, 5), (150, 152, 3), (164, 156, 3)], "#7fe8f0"))
                           + line("M340 184 C334 172 334 160 348 152", 4, "#4a5664") + look(322, 144, 15, "#d9e8f0", INKY) + fan("p", 280, 188, 150, 36, 24, fur("#8f9ca8"), 3)),
    "Black dragonfish": ("swim", .4, eel("#26242c", [(20, 176, 5), (70, 172, 11), (140, 166, 16), (210, 170, 18), (280, 174, 19), (340, 168, 21), (380, 166, 17), (404, 172, 8)], spots([(x, 178, 3) for x in range(60, 330, 18)], "#6fa8f0") + '<ellipse cx="354" cy="176" rx="9" ry="5" fill="#ff5a4a"/>', eye=(370, 158, 6), iris="#8fd0e8", mouth="M410 176 C392 186 370 186 350 182",
                                             over=line("M380 184 C376 214 390 236 372 262", 3, "#4a4654") + '<circle cx="372" cy="264" r="7" fill="#ffd23c"/>' + fangs([(402, 176, 12), (390, 180, 11), (378, 182, 10)], w=3)) + fin("d", 70, 164, 0, 30, 18, 12, fur("#3a3742")) + caudal("t", 24, 176, 0, 34, 26, 26, .4, fur("#3a3742"), 2)),
    "Tripod fish": ("swim", .35, line("M112 176 C70 240 40 280 20 330 M292 196 C300 250 300 290 296 340 M280 196 C274 250 262 290 250 340", 4.5, "#b8a88c") + swift("#b8a88c", "#e4dcc8", THIN, (42, 34, .5), (214, 36, 30, 22), None, (160, 20, 26, 14), eye=(378, 164, 3.5), pect=None, pelvic=False, over=line("M308 160 C280 120 240 90 190 80 M308 164 C270 140 230 120 176 116", 3, "#8f8068"))),
    "Blobfish": ("swim", .3, caudal("t", 130, 196, 0, 48, 28, 24, .95, fur("#d9a39a"), 3) + shaded("body", "M126 184 C160 160 190 120 250 104 C320 90 372 124 376 176 C388 214 360 248 312 250 C250 256 180 230 126 206Z", *fur("#e8b4aa", .3, .22)) + fan("p", 262, 222, 150, 50, 36, fur("#d9a39a"), 4)
                 + shaded("nose", "M352 156 C376 148 400 164 398 186 C394 204 366 204 356 190Z", *fur("#e8a89e", .3, .2)) + line("M372 218 C352 206 326 208 306 226", 6, "#a86a64") + look(322, 156, 8, "#f4ece4", "#8a5a54") + look(362, 142, 7, "#f4ece4", "#8a5a54")),
    "Slender snipe eel": ("swim", 1.3, shaded("body", tube((-70, 196, 1.2), (0, 168, 3), (80, 190, 5), (170, 166, 8), (260, 180, 10), (330, 164, 11), (356, 162, 8)), *fur("#7a5f4c"), "") + line("M354 158 C390 156 420 146 446 128 M354 166 C390 168 420 178 446 196", 4.5, "#5f4838") + look(344, 158, 6, "#d9e0e4", INKY)),
    "Pacific grenadier": ("swim", .9, reef("#8a7f7c", [(-20, 180, 2), (60, 178, 6), (140, 174, 17), (220, 170, 34), (296, 168, 44), (350, 172, 34), (384, 180, 14)], (10, 6, 1), d=(34, 50, 44), a=(8, 34, 14), eye=(344, 160, 14), iris="#a8c8e0", pect=(280, 180, 44, 24), marks="", under=edge("dl", [(-20, 180, 2), (60, 178, 6), (140, 174, 17), (220, 170, 34), (296, 168, 44)], 6, 34, 8, fur("#6f6562"), 1, .4, 0))),
    "Greenland shark": ("swim", 5, shark("#6d6862", "#7f7a72", p=[(64, 170, 9), (112, 168, 22), (180, 165, 40), (250, 165, 47), (322, 167, 41), (374, 170, 28), (402, 172, 14)], d1=(214, 24, 38, 14), d2=(130, 20, 30, 12), anal=None, pect=(296, 48, 38, 26), eye=(370, 161, 4), iris="#a8d0c8", marks=spots([(150, 150, 3), (190, 140, 3), (230, 150, 3), (270, 136, 3), (300, 156, 3), (210, 164, 3)], "#8d877f"))),
    "Bluntnose sixgill shark": ("swim", 4.5, shark("#7a6f5f", "#b3a894", d1=(130, 34, 40, 20), d2=None, anal=(118, 22, 30, 14), tail=(-60, 104, 26), pect=(288, 56, 44, 34), eye=(370, 160, 8), iris="#5fe0b0", gill=(296, 48, 6))),
    # seahorses, pipefish and sea dragons
    "Tiger tail seahorse": ("drift", .17, seahorse("#e8c04c", "#4a3a26", knobs=3)),
    "Lined seahorse": ("drift", .15, seahorse("#8a6244", marks=line("M196 80 C214 110 206 150 222 200 M206 74 C226 110 220 150 236 204 M214 60 q20 -12 44 0 M212 74 q26 10 50 4", 2.6, "#f0e2cc"), knobs=4)),
    "Big-belly seahorse": ("drift", .3, seahorse("#d9b07a", belly_=1.35, marks="".join(spots([(x, y, 3.4)], "#7a5230") for x, y in ((230, 60), (244, 50), (222, 80), (214, 100), (226, 116), (212, 130), (232, 140), (246, 160), (228, 164), (258, 176), (240, 186), (250, 206))), crest_=(6, 9))),
    "Zebra seahorse": ("drift", .09, seahorse("#f4efe0", "#2a2622", dark="#8a8478")),
    "Long-snouted seahorse": ("drift", .15, seahorse("#7f7a3c", snout=1.3, extra=line("M232 38 l-14 -30 M240 36 l2 -32 M222 48 l-24 -20 M206 66 l-26 -8 M198 100 l-26 -4 M194 126 l-26 2", 5, "#7f7a3c"), marks=spots([(226, 60, 2.6), (220, 90, 2.6), (216, 120, 2.6), (240, 150, 2.6), (236, 180, 2.6)], "#e9e6c0"))),
    "Pygmy seahorse": ("drift", .02, seahorse("#e8b4bc", snout=.35, belly_=1.12, crest_=(3, 4), dark="#d98a9a", marks=spots([(222, 56, 7), (246, 84, 6), (214, 86, 7), (204, 116, 8), (228, 134, 8), (214, 150, 7), (244, 160, 9), (260, 184, 7), (236, 190, 7), (250, 212, 6), (228, 246, 5)], "#e0506a"))),
    "Leafy sea dragon": ("drift", .3, (dragon := lambda skin, flap, rows, marks="": leaves(rows[::2], mix(flap, "#1e120c", .2)) + shaded("body", tube((40, 262, 2), (76, 250, 5), (116, 226, 8), (160, 204, 13), (206, 190, 24), (256, 176, 24), (292, 146, 13), (310, 112, 12), (334, 96, 17)), *fur(skin), marks) + shaded("hd", "M322 82 C340 74 354 80 362 92 L426 104 C434 106 434 118 424 117 L352 112 C338 116 324 112 318 102Z", *fur(skin)) + leaves(rows[1::2], flap) + look(344, 94, 6, "#f7f0d9", INKY))(
        "#c8b04c", "#7fa04c", [(60, 254, 130, 1), (84, 246, 240, 1), (110, 230, 110, 1.1), (136, 214, 250, 1.1), (168, 208, 100, 1.2), (190, 172, 260, 1.4), (226, 208, 80, 1.3), (232, 160, 280, 1.3), (268, 190, 60, 1.1), (276, 144, 220, 1.1), (300, 110, 190, 1), (330, 82, 270, 1), (322, 84, 235, 1), (352, 110, 80, .9)], line("M190 170 l12 40 M212 166 l12 46 M236 160 l12 44", 4, "#f0e8b0"))),
    "Weedy sea dragon": ("drift", .4, dragon("#c8503c", "#6b3a5a", [(76, 250, 90, .6), (96, 238, 270, .6), (150, 208, 90, .7), (156, 194, 270, .7), (204, 212, 90, .8), (210, 168, 270, .8), (330, 82, 270, .6), (300, 116, 200, .5)], line("M190 170 l10 36 M208 166 l10 40 M226 162 l10 40 M244 158 l10 38", 4, "#7a5ad0") + spots([(120, 222, 3), (150, 206, 3), (172, 198, 3), (200, 190, 3), (222, 186, 3), (262, 172, 3), (290, 146, 3), (308, 112, 3)], "#ffe27a"))),
    "Banded pipefish": ("swim", .18, caudal("t", 56, 172, 0, 34, 24, 24, 1.05, fur("#d9382c"), 3) + shaded("body", tube(*(q := [(48, 172, 3), (120, 170, 7), (200, 169, 9), (280, 169, 9), (330, 168, 9), (352, 168, 5), (420, 170, 4)])), *fur("#f4e8c8"), rings(q, 4, 1, "#5a2430")) + fan("d", 226, 162, 200, 22, 16, fur("#f4e8c8"), 2) + look(338, 165, 5, "#f0c83c", INKY)),
    "Ornate ghost pipefish": ("drift", .12, fan("t", 124, 176, 176, 62, 62, fur("#c8323c"), 5) + "".join(line(f"M{x} {y} l{a} {b}", 5, "#c8323c") for x, y, a, b in ((190, 146, -8, -26), (220, 142, -4, -28), (250, 146, 2, -26), (280, 154, 8, -22), (200, 192, -8, 24), (290, 184, 8, 22), (340, 158, 8, -20), (372, 160, 6, -16), (356, 182, 4, 18))) + fan("pv", 236, 188, 104, 74, 60, fur("#d9483c"), 5) + fin("d", 262, 150, 0, 26, 50, 20, fur("#d9483c"))
                              + trunk("body", (q := [(116, 176, 6), (160, 172, 13), (220, 168, 23), (274, 170, 19), (312, 170, 14), (344, 170, 9), (420, 172, 7)]), fur("#f2d9c8"), None, "".join(line(f"M{x} 130 q10 40 -4 80", 6, "#c8323c") for x in range(136, 424, 17))) + look(320, 164, 6, "#f7f0d9", INKY)),
    # octopus, squid and cuttlefish
    "Blue-ringed octopus": ("drift", .15, octopus("#e8c86a", (rg := lambda rows: "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a87a30"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#1f7ae8" stroke-width="4"/>' for x, y, r in rows))([(204, 86, 9), (238, 78, 9), (260, 104, 9), (222, 112, 10), (186, 116, 9), (246, 136, 8), (206, 140, 8), (224, 190, 9)]), on_arm=lambda x, y, a, w: rg([(round(x), round(y), w * .5)]))),
    "Mimic octopus": ("drift", .6, octopus("#8a5a3c", '<path d="M170 100 C200 116 250 116 280 100 V114 C250 130 200 130 170 114Z M174 138 C200 148 250 148 274 138 V148 C250 158 200 158 174 148Z" fill="#f4ead8"/>', arms="#f0e4d0", sucker="#b08a6c", on_arm=lambda x, y, a, w: line(f"M{x - sin(a) * w * .75:.1f} {y + cos(a) * w * .75:.1f} L{x + sin(a) * w * .75:.1f} {y - cos(a) * w * .75:.1f}", 8, "#8a5a3c"))),
    "Giant Pacific octopus": ("drift", 4.3, octopus("#b8402c", line("M190 84 q14 10 30 2 M232 76 q14 8 28 2 M184 108 q18 12 36 2 M234 106 q18 10 34 0 M200 132 q12 8 24 0", 4, "#8a2a1e"), sucker="#f7d9cc")),
    "Dumbo octopus": ("drift", .3, shaded("e1", "M176 96 C140 60 104 66 108 92 C112 118 146 126 178 124Z", *fur("#f0b8a0")) + shaded("e2", "M272 96 C308 60 344 66 340 92 C336 118 302 126 270 124Z", *fur("#f0b8a0")) + shaded("sk", "M160 160 C120 200 96 244 104 264 C120 262 128 256 138 268 C150 262 160 262 172 276 C186 266 196 266 210 280 C222 268 232 268 244 280 C254 266 264 266 280 274 C290 262 300 262 312 268 C322 256 330 260 344 262 C350 244 328 200 288 160Z", *fur("#f2a890"), line("M180 176 C160 210 146 236 140 262 M208 180 C200 216 200 244 208 272 M240 180 C248 216 248 244 242 272 M268 176 C288 210 302 236 308 262", 4, "#d9826a"))
                       + shaded("hd", "M150 162 C144 90 176 56 224 56 C272 56 304 90 298 162 C270 190 178 190 150 162Z", *fur("#f7c0a8")) + look(188, 136, 11, "#e9f0f4", INKY) + look(260, 136, 11, "#e9f0f4", INKY)),
    "Vampire squid": ("drift", .3, shaded("e1", "M180 92 C156 62 130 62 132 84 C136 104 160 112 184 112Z", *fur("#8a2430")) + shaded("e2", "M268 92 C292 62 318 62 316 84 C312 104 288 112 264 112Z", *fur("#8a2430")) + shaded("sk", "M162 170 C136 210 112 260 118 300 L138 272 L156 308 L176 276 L196 314 L214 278 L224 318 L236 278 L254 314 L272 276 L292 308 L310 272 L330 300 C336 260 312 210 286 170Z", *fur("#7a1a28"), line("M186 180 L160 296 M206 184 L198 304 M242 184 L252 304 M262 180 L288 296", 4, "#4f0f1a"))
                       + shaded("hd", "M156 172 C146 100 180 56 224 56 C268 56 302 100 292 172 C268 196 180 196 156 172Z", *fur("#9a2434")) + look(188, 154, 14, "#4fb4e8", "#33080f") + look(260, 154, 14, "#4fb4e8", "#33080f")),
    "Common cuttlefish": ("swim", .45, squid("#a5814f", fins="skirt", marks="".join(line(f"M{x} 128 q12 20 0 40 q-10 18 4 40", 6, "#f0e0c0") for x in range(100, 270, 22)), arm=78, eye_=(300, 160, 13), iris="#e8c84c", tent=False, over='<path d="M291 160 q5 7 9 0 q5 7 9 0" fill="none" stroke="#17130d" stroke-width="5"/>')),
    "Flamboyant cuttlefish": ("crawl", .08, squid("#6b2f4a", [(96, 170, 8), (130, 168, 34), (190, 164, 52), (250, 166, 46), (290, 170, 32), (322, 173, 26)], "skirt", '<path d="M110 120 C150 150 170 180 150 220 L180 220 C200 180 180 150 150 110Z M210 100 C230 140 240 180 220 226 L246 226 C264 180 256 140 240 100Z" fill="#ffd23c"/>' + line("M116 196 q40 20 90 18", 8, "#f4ead8"), 60, (300, 162, 12), "#e8c84c", False, arm_c="#d93a7a")),
    "Caribbean reef squid": ("swim", .25, squid("#c8a890", [(80, 170, 6), (120, 170, 24), (186, 169, 35), (252, 169, 36), (290, 170, 28), (322, 171, 24)], "skirt", spots([(130, 160, 3), (156, 150, 3), (180, 164, 3), (206, 148, 3), (230, 162, 3), (160, 178, 3), (210, 180, 3)], "#7a4a3c"), 60, (298, 164, 14), "#4fc8b4", False)),
    "Humboldt squid": ("swim", 1.8, squid("#b8382c", belly=None, marks=line("M110 160 q80 -14 150 0", 4, "#8a2018"), arm=80)),
    "Bobtail squid": ("swim", .05, squid("#d99a5c", [(140, 170, 26), (168, 169, 42), (214, 168, 52), (258, 169, 48), (290, 170, 38), (320, 172, 32)], "ears", spots([(170, 150, 4), (190, 170, 4), (210, 144, 4), (230, 166, 4), (250, 146, 4), (200, 192, 4), (240, 190, 4), (270, 170, 3), (180, 130, 3)], "#8a3f2a"), 46, (300, 160, 15), "#e8d87a", False)),
    # shells, sea slugs and other molluscs
    "Queen conch": ("crawl", .25, snail(shaded("sh", "M84 196 L124 158 L132 122 L164 134 L176 86 L210 112 L232 66 L262 108 C320 118 350 150 346 200 C330 226 270 230 220 224 C160 220 110 214 84 196Z", *fur("#e8c8a0"), line("M132 122 C150 160 150 190 140 214 M176 86 C200 130 200 180 186 222 M232 66 C250 120 250 180 236 226", 4, "#c8986a") + '<path d="M262 120 C320 126 344 156 340 200 C324 214 296 214 276 206 C290 180 286 150 262 120Z" fill="#f28fa0"/>'), "#8a8a6a")),
    "Tiger cowrie": ("crawl", .1, snail(shaded("sh", "M108 176 C110 116 170 88 232 90 C296 92 336 126 336 174 C336 204 300 216 224 216 C150 216 108 206 108 176Z", *fur("#f4ead8"), spots([(140, 160, 9), (164, 134, 10), (196, 114, 9), (228, 108, 9), (262, 116, 10), (292, 136, 9), (312, 162, 8), (176, 166, 11), (208, 144, 11), (244, 146, 11), (276, 166, 10), (222, 180, 10), (150, 190, 8), (190, 196, 8), (256, 196, 8), (298, 188, 8)], "#5a3a24")), "#6a6460", 340)),
    "Triton's trumpet": ("crawl", .4, snail(shaded("sh", tube((40, 96, 3), (84, 112, 14), (134, 132, 26), (194, 154, 42), (258, 172, 54), (312, 182, 42)), *fur("#e8d0a0"), "".join(line(f"M{x} {y} q24 {h * .5} -6 {h}", 7, "#a8623a") for x, y, h in ((72, 92, 34), (96, 96, 50), (122, 100, 62), (150, 104, 80), (180, 108, 94), (212, 112, 108), (244, 116, 116), (276, 124, 110))) + '<ellipse cx="318" cy="184" rx="20" ry="36" fill="#f08a4c"/>'), "#c8a878", foot_marks=spots([(120, 240, 4), (170, 244, 4), (220, 242, 4), (290, 232, 4), (340, 224, 4)], "#7a4a2a"))),
    "Violet sea snail": ("drift", .04, "".join(f'<circle cx="{150 + i * 22}" cy="{92 - (i % 3) * 9}" r="16" fill="#e8f4fa" stroke="#a9c8d9" stroke-width="3"/>' for i in range(8)) + line("M240 104 V150", 9, "#8a6ad0") + '<circle cx="224" cy="190" r="16" fill="#6a4ab0"/>' + (soft.coil("sh", 224, 190, 82, 2.6, 2.4, 330, fur("#9a7ad9"), 0)[0]) + line("M290 150 q24 -14 40 -10 M296 160 q20 -2 36 8", 8, "#6a4ab0")),
    "Spanish dancer": ("swim", .4, slug("#e0302c", "#ff8a9a", "#e8502c", spots([(120, 176, 4), (150, 164, 4), (180, 184, 4), (210, 162, 4), (240, 180, 4), (270, 164, 4), (300, 182, 4)], "#ffb0a8"), "#c8202c", frill=15)),
    "Anna's sea slug": ("crawl", .05, slug("#4a86e8", "#ff9a2e", "#ff9a2e", line("M90 178 C160 146 280 146 360 180 M90 188 C160 206 280 208 356 194", 7, "#16182a") + line("M150 176 H280", 7, "#16182a"))),
    "Sea bunny": ("crawl", .025, slug("#fbf8f0", "#f4efe2", "#e8dcc0", "".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#33241c"/>' for x, y in ((100, 178), (124, 168), (146, 184), (164, 162), (186, 178), (206, 160), (226, 184), (246, 164), (268, 180), (290, 164), (312, 182), (334, 172), (200, 194), (160, 196), (252, 196), (300, 196))), "#3a2a24", [(110, 184, 16), (150, 178, 32), (204, 174, 42), (264, 175, 42), (316, 180, 32), (350, 186, 18)])),
    "Leaf sheep": ("crawl", .008, "".join(leaves([(x, 200 - b, r, 1.15) for x, b, r in ((90, 0, 200), (120, 6, 220), (150, 10, 235), (186, 12, 250), (222, 12, 265), (258, 10, 285), (112, 0, 240), (170, 6, 265), (210, 6, 290), (240, 2, 300))], "#6fc04a")) + spots([(46, 184, 4), (92, 160, 4), (124, 150, 4), (172, 144, 4), (222, 144, 4), (274, 152, 4)], "#e86a9a") + shaded("bd", tube((60, 206, 6), (130, 204, 14), (230, 200, 20), (310, 196, 24), (352, 196, 20)), *fur("#f4f6e4")) + line("M326 180 q-4 -26 -16 -38 M344 178 q8 -26 24 -34", 9, "#33383c") + look(334, 192, 5, "#17130d", INKY) + look(354, 194, 5, "#17130d", INKY) + spots([(326, 204, 5)], "#f7b0b8")),
    "Spotted sea hare": ("crawl", .2, slug("#8a7a4c", "#7a6a3e", "#a8965f", "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="#33291a" stroke-width="3.500"/>' for x, y in ((110, 180), (150, 168), (176, 190), (208, 166), (240, 188), (270, 164), (304, 184), (336, 176))), "#8a7a4c", [(56, 192, 8), (106, 180, 28), (180, 168, 46), (258, 170, 44), (324, 180, 28), (372, 190, 14)])),
    "Sea angel": ("drift", .04, shaded("w1", "M206 130 C160 96 110 104 100 126 C120 156 170 162 212 154Z", *fur("#cfe4f4")) + shaded("w2", "M242 130 C288 96 338 104 348 126 C328 156 278 162 236 154Z", *fur("#cfe4f4")) + shaded("bd", tube((224, 290, 2), (224, 240, 15), (224, 184, 25), (224, 136, 18), (224, 104, 20), (224, 88, 14)), *fur("#dcecf8"), '<ellipse cx="224" cy="186" rx="13" ry="32" fill="#f08a4c"/><circle cx="224" cy="108" r="9" fill="#f0a070"/>') + line("M214 80 l-8 -20 M234 80 l8 -20", 7, "#f0a070")),
    # crabs, shrimps and cousins
    "Atlantic blue crab": ("crawl", .2, crab("#6f8a5a", "#3f78c8", "#5f9ad0", 92, 40, 74, 9, 1.05, claw_tip="#e0503c", spikes=9, paddles=True)),
    "Sally Lightfoot crab": ("crawl", .16, crab("#e0402c", "#e85a3c", "#d9382c", 66, 50, 92, 11, .85, marks=spots([(-40, -10, 4), (-20, -24, 4), (4, -14, 4), (24, -26, 4), (42, -8, 4), (-6, 10, 4), (22, 8, 4), (-28, 12, 4)], "#f7e0a0") + line("M-50 14 q50 20 100 0", 5, "#4aa0c8"), bands="#f0a03c")),
    "Red king crab": ("crawl", 1.5, crab("#a8322c", "#b83a30", "#a8322c", 58, 48, 132, 11, 1, spikes=13, n=3, marks=spots([(-34, -8, 5), (-14, -22, 5), (12, -20, 5), (34, -6, 5), (0, 0, 5), (-20, 14, 5), (20, 14, 5)], "#d9685a"), claw_tip="#f0d8c0")),
    "Japanese spider crab": ("crawl", 3.7, crab("#e07a3c", "#e88a4c", "#e07a3c", 40, 46, 172, 8, .8, spikes=7, bands="#f7e8d0", marks=spots([(-16, -10, 4), (12, -16, 4), (0, 6, 4), (20, 8, 4), (-18, 14, 4)], "#f2a870"))),
    "Boxer crab": ("crawl", .03, crab("#f0d8b8", "#f0d8b8", "#e8c8b0", 58, 44, 62, 7, .55, marks=line("M-60 -10 L-30 -30 L0 -8 L30 -30 L60 -10 M-40 26 L-24 0 L0 -8 L24 0 L40 26", 4, "#8a3a4a"), bands="#c84a5a", over="".join(at(s * 64, -86, 0, "".join(line(f"M0 6 L{20 * cos(k):.0f} {-20 + 20 * sin(k):.0f}", 6, "#f7c8d4") for k in (3.4, 4, 4.7, 5.4, 6))) for s in (-1, 1)))),
    "Porcelain crab": ("crawl", .03, crab("#f7f0e4", "#f7f0e4", "#f0e4d4", 56, 50, 58, 9, 1.15, n=3, marks=spots([(-30, -12, 5), (-10, -26, 4), (14, -14, 5), (32, -20, 4), (-18, 8, 5), (10, 14, 5), (34, 8, 4)], "#c8322c"), over="".join(spots([(s * x, y, 3.6)], "#c8322c") for s in (-1, 1) for x, y in ((72, -82), (82, -100), (76, -116), (90, -66))))),
    "Ghost crab": ("crawl", .1, crab("#e8dcb8", "#f4ecd4", "#e4d4a8", 62, 46, 84, 9, .8, marks=line("M-40 -10 q20 14 40 0 q20 14 40 0", 3.4, "#c8b484"))),
    "Skunk cleaner shrimp": ("crawl", .06, shrimp("#f0a050", marks='<path d="M60 240 C84 170 150 124 214 116 C280 118 330 140 360 170 L352 178 C316 156 276 142 214 140 C156 146 108 182 84 240Z" fill="#d9241e"/><path d="M96 180 C130 146 170 130 214 128 C270 130 316 146 350 172 L348 176 C312 154 270 138 214 136 C172 138 132 154 100 190Z" fill="#fff"/>', tail="#d9241e")),
    "Peppermint shrimp": ("crawl", .04, shrimp("#f2c8a8", marks="".join(line(f"M{x} 110 q14 50 -8 100", 5, "#d9382c") for x in range(90, 340, 19)), feelers="#e86a5a", tail="#e88a7a")),
    "Harlequin shrimp": ("crawl", .05, shrimp("#fbf4ec", "#8a9ad9", spots([(110, 184, 11), (140, 160, 13), (176, 140, 13), (168, 176, 10), (212, 158, 15), (252, 146, 13), (246, 180, 11), (290, 168, 11)], "#d9709a"), "#d9a0c0", humped=8, claws=shaded("c1", "M312 184 C350 176 392 190 402 220 C392 250 350 256 326 236Z", *fur("#fbf4ec"), spots([(346, 208, 11), (374, 222, 10), (352, 236, 8)], "#d9709a")))),
    "Giant tiger prawn": ("crawl", .3, shrimp("#8a8a6a", "#c86a4c", "".join(bar(x, 11, "#33342c", 8, 90, 240) for x in range(96, 320, 32)), "#c86a4c")),
    "Giant isopod": ("crawl", .35, "".join(line(f"M{x} 196 l{-6 + i * 2} 34 l8 18", 7, "#8f8a9a") for i, x in enumerate(range(140, 330, 28))) + line("M368 176 C400 160 430 160 456 172 M366 184 C396 184 420 196 440 212", 5, "#a8a2b0") + shaded("tl", "M96 170 L52 158 L40 178 L48 200 L92 206Z", *fur("#a59fae")) + shaded("sh", "M84 200 C88 140 150 112 224 112 C304 112 368 140 378 188 C376 204 360 210 340 210 H110 C96 210 86 208 84 200Z", *fur("#c4bccb"), "".join(line(f"M{x} 106 q-18 50 -6 108", 4, "#8f8a9a") for x in range(126, 350, 29))) + '<path d="M344 162 L370 168 L362 184 L342 180Z" fill="#17131c"/>'),
    "Slipper lobster": ("crawl", .3, above("".join(line(f"M{x} -40 l{-10 + i * 6} -44 l-10 -14", 8, "#a8623a") for i, x in enumerate((0, 22, 44, 62))) + shaded("pl", "M100 0 V-8 C116 -40 150 -56 172 -44 C178 -28 170 -8 160 2Z", *fur("#b8743c"), line("M116 -8 L160 -36 M120 -2 L168 -18", 3, "#7a4424")) + shaded("bd", "M112 60 V0 C112 -40 84 -56 40 -54 C0 -52 -30 -44 -60 -34 C-90 -28 -100 -18 -104 4 V60Z", *fur("#a8623a"), line("M-16 -60 V4 M-40 -60 V4 M-62 -50 V4 M-84 -40 V4", 4, "#7a4424") + spots([(60, -30, 5), (36, -18, 5), (12, -34, 5), (80, -14, 4), (8, -10, 4)], "#e0a87a")) + shaded("tf", "M-84 -8 C-112 -10 -140 -26 -160 -30 C-172 -18 -174 -4 -174 4 V60 H-84Z", *fur("#b8743c")) + '<circle cx="92" cy="-34" r="6" fill="#17131c"/>')),
    # stars, urchins and other spiny skins
    "Blue sea star": ("crawl", .3, star(5, 128, 30, "#3a6ad9", rot=-pi / 2, blunt=.55, dot=("#6f9cf4", 4, (.3, .5, .7, .88)))),
    "Crown-of-thorns starfish": ("crawl", .35, star(15, 122, 78, "#7a4a6a", rot=-pi / 2, blunt=.5, extra="".join(line(f"M{r * .8 * cos(a):.0f} {r * .8 * sin(a):.0f} L{(r + 18) * cos(a):.0f} {(r + 18) * sin(a):.0f}", 5, "#d9705a") for i in range(30) for a, r in ((2 * pi * i / 30 - pi / 2, 122 if not i % 2 else 80),)), dot=("#e0705a", 6, (.25, .45, .65, .85)))),
    "Sunflower star": ("crawl", .8, star(20, 128, 78, "#e8743c", rot=-pi / 2, blunt=.5, dot=("#f7b48c", 4, (.35, .55, .75, .9)), marks='<circle r="34" fill="#c8562c" fill-opacity=".5"/>')),
    "Bat star": ("crawl", .2, star(5, 124, 78, "#d9402c", rot=-pi / 2, blunt=.7, marks=spots([(0, -60, 9), (40, 10, 9), (-44, 16, 8), (10, 60, 8), (-20, -20, 9), (24, -30, 7)], "#f0803c"))),
    "Chocolate chip star": ("crawl", .3, star(5, 128, 56, "#e8d0a4", rot=-pi / 2, blunt=.6, dot=("#4a2c1c", 9, (.32, .56, .8)))),
    "Royal starfish": ("crawl", .2, star(5, 128, 44, "#5a2f9a", rot=-pi / 2, blunt=.5, extra=star(5, 136, 54, "#f0902c", rot=-pi / 2, blunt=.6).replace("translate(224 166)", "translate(0 0)").replace('"st', '"so').replace("#st", "#so"))),
    "Long-spined sea urchin": ("crawl", .5, urchin("#23222c", "#2e2c3a", 34, 156, 44, 3.2, inside=spots([(0, -4, 8)], "#f08a3c") + spots([(-22, -16, 3), (22, -16, 3), (-22, 16, 3), (22, 16, 3), (0, 26, 3)], "#5fa8f0"))),
    "Slate pencil urchin": ("crawl", .25, urchin("#7a2f2a", "#c8503c", 16, 128, 52, 11, "#f2d0b8", spike_tip=9)),
    "Sand dollar": ("crawl", .08, shaded("sd", "M224 60 A108 104 0 1 1 223.900 60Z", *fur("#8a6a86"), "".join(at(224, 164, 72 * i, '<path d="M0 -8 C-20 -30 -18 -62 0 -74 C18 -62 20 -30 0 -8Z" fill="none" stroke="#d9c4d4" stroke-width="5"/>') for i in range(5)) + '<circle cx="224" cy="164" r="7" fill="#d9c4d4"/>')),
    "Sea pig": ("crawl", .12, "".join(line(f"M{x} 206 q{b} 26 {b * .3:.0f} 52", 17, "#e8a0a0") for x, b in ((130, -6), (170, 6), (214, -4), (258, 6), (300, 8))) + line("M150 132 C140 90 120 70 96 62 M190 124 C190 84 180 60 164 44 M250 124 C262 86 276 66 298 54 M284 134 C304 104 324 90 350 86", 12, "#f0b4b0") + shaded("bd", "M92 176 C92 136 150 118 218 118 C290 118 344 138 350 176 C350 214 290 226 218 226 C146 226 92 214 92 176Z", *fur("#f2b8b4")) + "".join(line(f"M340 {y} l28 {b}", 9, "#e08a8a") for y, b in ((184, 4), (196, 10), (206, 18)))),
    # jellyfish
    "Moon jelly": ("drift", .4, jelly("#cfe0f2", "#e4e0f4", "#dcecfa", 104, 78, 26, 34, "".join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="12" fill="none" stroke="#b07ad0" stroke-width="7"/>' for x, y in ((-44, -40), (44, -40), (-16, -62), (18, -26))), 74, thick=9)),
    "Compass jellyfish": ("drift", .8, jelly("#f0d9b0", "#f4e4c8", "#c8986a", 90, 80, 14, 150, "".join(f'<path d="M0 -84 L{x - 8} 14 L{x + 8} 14Z" fill="none" stroke="#8a4a24" stroke-width="5"/>' for x in (-76, -48, -18, 18, 48, 76)) + '<circle cx="0" cy="-82" r="9" fill="#8a4a24"/>', 130)),
    "Pacific sea nettle": ("drift", 3, jelly("#d98a2c", "#f4dcb0", "#8a2c1c", 90, 88, 14, 190, arm=190, thick=15)),
    "Fried egg jellyfish": ("drift", .4, jelly("#f4ead0", "#a87ac8", "#8a5ab0", 110, 46, 0, 10, '<path d="M-54 -12 C-50 -84 50 -84 54 -12Z" fill="#f0a02c"/>', 60, na=9, thick=13, over='<path d="M-52 -26 C-46 -92 46 -92 52 -26 C20 -14 -20 -14 -52 -26Z" fill="#f5a92e"/><path d="M-34 -50 C-26 -70 -8 -76 6 -75" fill="none" stroke="#ffe0a0" stroke-width="7" stroke-linecap="round"/>' + spots([(-36, 58, 7), (-18, 62, 7), (0, 58, 7), (18, 62, 7), (36, 58, 7)], "#5a3aa0"))),
    "Mauve stinger": ("drift", .5, jelly("#c86ab0", "#e08ac8", "#a84a90", 78, 84, 8, 180, "".join(spots([(x, y, 4)], "#f4c0e4") for x, y in ((-50, -30), (-30, -56), (-6, -72), (20, -60), (44, -36), (-16, -34), (12, -30), (32, -14), (-38, -10), (56, -14))), 110)),
    "Crystal jelly": ("drift", .2, jelly("#d9f0ee", "#c8e8e4", "#e4f8f4", 98, 80, 40, 46, "".join(line(f"M0 -78 Q{x * .8:.0f} -60 {x} 8", 2.4, "#a8d8d4") for x in range(-90, 91, 15)), 24, na=2, thick=7, over=line("M-96 2 q96 22 192 0", 5, "#5ff0a0"))),
    "Cannonball jellyfish": ("drift", .2, jelly("#e8e0dc", "#d9c8c4", "#ffffff", 84, 104, 0, 10, '<path d="M-100 -18 C-40 0 40 0 100 -18 V30 H-100Z" fill="#8a4a3c"/>', 52, na=8, thick=15)),
    "By-the-wind sailor": ("drift", .07, "".join(line(f"M{110 + i * 17} 196 q{6 if i % 2 else -6} 20 0 38", 6, "#2f4fc0" if i % 2 else "#4a6ae0") for i in range(14)) + shaded("sl", "M126 178 C160 150 216 70 268 66 C296 96 316 140 328 176Z", *fur("#d4ecf8"), line("M150 170 C200 130 240 90 268 72 M190 174 C224 140 254 110 280 92 M236 176 C260 150 280 130 296 120", 3, "#a8cfe4")) + shaded("ft", "M94 186 C120 164 326 164 354 186 C344 208 104 208 94 186Z", *fur("#3a5ad0"), line("M112 184 C160 174 290 174 336 184", 4, "#8fb0f4"))),
    # whales, dolphins, sea cows, seals and a penguin
    "Dugong": ("swim", 2.7, whale("#9a958f", "#bdb7af", [(66, 172, 8), (114, 170, 24), (184, 167, 44), (256, 167, 50), (318, 169, 40), (358, 176, 30), (382, 188, 21)], None, mouth="M394 206 C382 204 370 206 360 212", eye_=(352, 164, 4.5), over=line("M390 184 l14 4 M390 194 l14 8 M384 204 l10 12", 1.8, "#fff6e8") + '<ellipse cx="380" cy="172" rx="5" ry="3" fill="#4a4642"/>')),
    "Common dolphin": ("swim", 2.2, beak("#3a4350") + whale("#3a4350", "#f4f3ee", marks='<path d="M250 210 C256 172 300 150 372 160 L366 180 C330 176 290 186 262 214Z" fill="#e0c078"/><path d="M250 176 C200 150 140 156 60 168 L60 182 C140 176 200 186 246 206Z" fill="#9aa4ae"/>', mouth="M386 178 h1", d=(214, 46, 40, 26))),
    "Spinner dolphin": ("swim", 2, beak("#5a6470", 378) + whale("#5a6470", "#f4f3ee", marks=stripe(M_, .05, 16, "#8d98a2"), mouth="M386 178 h1", d=(214, 48, 44, 8))),
    "Risso's dolphin": ("swim", 3.5, whale("#a3a9ad", "#e4e7e8", [(64, 172, 7), (112, 170, 20), (182, 167, 38), (254, 166, 46), (320, 165, 44), (362, 166, 36), (384, 172, 24)], (220, 62, 40, 28), marks=line("M150 160 l40 -14 M180 170 l50 8 M230 140 l30 16 M260 170 l44 -20 M280 180 l40 6 M200 150 l20 24 M310 150 l30 -14 M320 170 l30 10", 2.6, "#eef0f1"), eye_=(354, 162, 4.5), mouth="M402 182 C390 190 374 190 362 182")),
    "Long-finned pilot whale": ("swim", 5.5, whale("#2f3138", "#4a4c54", [(64, 172, 7), (112, 170, 20), (182, 167, 36), (254, 166, 42), (320, 164, 43), (366, 164, 37), (388, 168, 25)], (250, 42, 62, 34), eye_=(356, 166, 4), mouth="M408 178 C394 188 376 188 362 180", pect=(296, 84, 26))),
    "Minke whale": ("swim", 8, whale("#4a5560", "#eef0f0", [(54, 170, 7), (106, 169, 18), (178, 167, 36), (252, 168, 43), (322, 170, 36), (378, 171, 20), (418, 171, 6)], (158, 30, 32, 24), marks=line("M410 182 C360 200 300 206 240 200 M390 190 C340 208 290 214 240 208", 2.6, "#aab4ba"), eye_=(346, 168, 4.5), mouth="M418 174 C392 186 368 184 346 178", pect=(300, 50, 26), over=line("M272 214 l16 9", 9, "#f4f6f6"))),
    "Gray whale": ("swim", 13, whale("#7a8488", "#8f999c", [(50, 170, 8), (102, 168, 24), (176, 166, 44), (252, 167, 50), (322, 170, 42), (378, 175, 25), (412, 180, 9)], None, marks=spots([(130, 156, 5), (170, 140, 6), (210, 150, 5), (250, 134, 6), (290, 150, 5), (330, 150, 6), (360, 164, 5), (220, 176, 5), (180, 180, 5), (310, 180, 5)], "#c8ccc8"), eye_=(338, 176, 4.5), mouth="M414 184 C392 190 368 186 342 184", over=spots([(120, 142, 5), (136, 135, 5), (152, 129, 5), (104, 145, 4)], "#6a7478"))),
    "Bowhead whale": ("swim", 16, whale("#2e333c", "#3a404a", [(54, 172, 9), (106, 169, 30), (178, 165, 56), (252, 166, 64), (324, 170, 56), (376, 174, 34), (406, 176, 12)], None, marks='<path d="M420 196 C390 214 360 224 330 226 C330 208 350 196 420 184Z" fill="#eef0f0"/>', eye_=(320, 192, 4.5), mouth="M412 172 C380 160 344 164 326 184", pect=(284, 60, 42))),
    "Fin whale": ("swim", 22, whale("#56616c", "#eef0f0", [(30, 168, 7), (86, 167, 17), (166, 166, 31), (256, 167, 39), (340, 169, 33), (402, 169, 18), (438, 169, 6)], (118, 24, 26, 20), marks='<path d="M440 172 C400 186 360 190 330 186 L330 200 H440Z" fill="#f4f6f6"/>' + line("M424 184 C370 200 300 208 230 200 M400 192 C350 208 300 214 236 208", 2.4, "#a9b4bc"), eye_=(346, 168, 4), mouth="M440 172 C408 184 376 182 348 176", pect=(308, 42, 22))),
    "Leopard seal": ("swim", 3, "".join(at(70, 172, r, shaded(f"hf{i}", "M6 -8 C-20 -18 -50 -20 -70 -8 C-56 0 -30 8 6 8Z", *fur("#7a848c"))) for i, r in enumerate((14, -16))) + fan("pf", 296, 200, 80, 56, 34, far(fur("#7a848c")), 0) + trunk("body", (q := [(66, 172, 9), (120, 172, 24), (190, 170, 38), (262, 168, 42), (322, 164, 32), (358, 160, 25), (392, 166, 14)]), fur("#7a848c"), "#dfe3e4", dots(q, 5, 4, "#3f484f", .5, 8, 56) + dots(q, 5, 4, "#3f484f", .05, 10, 56) + dots(q, 6, 3.6, "#5f6a72", -.5, 10, 50))
                      + fan("p", 278, 198, 128, 66, 36, fur("#7a848c"), 0) + line("M404 172 C386 184 364 182 346 172", 3.6, "#33393f") + look(366, 152, 5, "#1c1614", "#33393f") + whiskers(394, 168, 20)),
    "Emperor penguin": ("swim", 1.2, at(78, 176, 0, '<path d="M6 -8 L-34 -16 L-28 -2 L-40 6 L-24 10 L6 8Z" fill="#33323a"/>') + fin("f2", 292, 196, -8, 30, 62, 40, far(fur("#33323a")), True) + trunk("body", [(74, 176, 9), (120, 174, 32), (190, 172, 48), (262, 170, 46), (318, 166, 31), (354, 162, 27), (382, 164, 14)], fur("#33323a"), None, '<path d="M60 184 C140 176 230 180 316 172 L330 250 H60Z" fill="#fbf8ee"/><path d="M286 210 C290 190 304 178 322 172 L340 196Z" fill="#ffe27a"/><path d="M314 170 C318 156 334 152 340 164 C340 178 326 184 314 182Z" fill="#ffb81e"/>')
                        + fin("f1", 262, 176, 4, 34, 74, 56, fur("#33323a"), True) + line("M390 160 C404 160 416 164 426 170", 7, "#26252c") + line("M390 167 L418 171", 4, "#e8804c") + look(362, 154, 5, "#4a3a2a", "#17161c")),
    # eels and bottom fish
    "Green moray": ("swim", 2, eel("#7a9a3c", [(18, 190, 6), (70, 168, 17), (130, 172, 25), (196, 190, 29), (262, 184, 32), (322, 162, 34), (366, 156, 28), (398, 162, 14)], ribbon="#6a8a30", eye=(374, 146, 6))),
    "Zebra moray": ("swim", 1, eel("#4a241c", EEL, rings(EEL, 5, 0 + 1, "#f7f0e4", 3, 70), eye=(374, 148, 5))),
    "Snowflake moray": ("swim", .7, eel("#f2eee0", EEL, "".join(dots(EEL, 6, r, "#2a2a30", o, s, 60) for r, o, s in ((9, .45, 4), (9, -.45, 7), (4, 0, 6))) + spots([(100, 166, 4), (160, 184, 4), (220, 188, 4), (290, 166, 4), (330, 160, 4)], "#ffcf2e"), eye=(374, 148, 5), iris="#ffcf2e")),
    "Ribbon eel": ("swim", 1, eel("#1f5fe0", (q := [(-30, 180, 2), (20, 158, 8), (84, 176, 13), (150, 194, 14), (220, 176, 15), (286, 158, 15), (344, 162, 14), (388, 160, 8)]), ribbon="#ffd21e", h=16, eye=(368, 154, 5), iris="#fff2a0", over=line("M392 158 q18 -14 28 -12 M392 162 q20 -2 28 8", 6, "#ffd21e") + line("M392 168 q-16 8 -34 3", 5, "#ffd21e"))),
    "Spotted garden eel": ("swim", .36, eel("#f4f0e6", (q := [(-20, 178, 3), (40, 166, 6), (110, 174, 9), (190, 186, 10), (270, 176, 11), (340, 164, 11), (376, 164, 7)]), "".join(dots(q, 3, 2, "#33302c", o, 2, 58) for o in (.5, -.3)) + '<circle cx="230" cy="182" r="9" fill="#26242a"/><circle cx="318" cy="167" r="8" fill="#26242a"/>', eye=(364, 160, 4.5), mouth="M382 168 q-8 3 -14 1")),
    "European conger": ("swim", 1.7, eel("#6f767c", None, belly="#c8cccd", ribbon="#4a5056")),
    "Stonefish": ("crawl", .35, reef("#8a5f4c", [(96, 180, 12), (136, 178, 32), (196, 172, 54), (262, 168, 66), (322, 172, 60), (360, 182, 42), (382, 190, 24)], (44, 34, 1.05), d=(8, 52, 22), a=(8, 24, 14), eye=(344, 134, 6), iris="#e8b04c", spiny=True, pect=(292, 206, 60, 56), marks=spots([(140, 170, 9), (170, 190, 10), (190, 150, 10), (222, 176, 11), (250, 130, 10), (270, 160, 9), (300, 140, 9), (240, 206, 10), (330, 170, 8)], "#6b4436") + spots([(160, 160, 6), (206, 200, 6), (232, 150, 6), (284, 184, 6), (316, 150, 5)], "#c89a7a"), lip="M396 168 C380 176 366 190 362 208")),
    "Painted frogfish": ("crawl", .2, "".join(line(f"M{x} 232 q{b} 22 {b * 1.6:.0f} 34 M{x + b * 1.4:.0f} 262 h18", 19, "#e0a02c") for x, b in ((196, -4), (276, 6))) + reef("#f2b83c", [(116, 174, 12), (150, 172, 40), (204, 168, 66), (262, 168, 76), (316, 172, 66), (350, 180, 44)], (52, 42, 1.08), d=(10, 34, 30), a=(8, 22, 26), eye=(326, 142, 6), iris="#fff2c0", pect=None, marks=spots([(170, 160, 10), (210, 130, 9), (240, 180, 12), (280, 130, 9), (200, 200, 9), (290, 200, 8)], "#d97a2c"), lip="M388 160 C370 170 356 190 352 212",
                                                 over=line("M334 110 C342 84 356 70 376 64", 3.4, "#d97a2c") + '<path d="M370 58 q14 -8 22 4 q-8 14 -22 8Z" fill="#f7e8c0"/>' + fin("h", 304, 112, 10, 26, 34, 18, fur("#e0a02c")))),
    "European plaice": ("crawl", .5, caudal("t", 92, 170, 0, 48, 34, 34, 1.05, fur("#8a7a54"), 4) + edge("d", (q := [(86, 170, 12), (124, 170, 34), (180, 170, 62), (244, 170, 70), (306, 170, 54), (352, 170, 30), (384, 170, 12)]), 6, 54, 24, fur("#7a6a46"), 1, .4, 3) + edge("a", q, 6, 48, 24, fur("#7a6a46"), -1, .4, 3) + shaded("body", tube(*q), *fur("#8f7e56"), spots([(130, 160, 7), (156, 190, 7), (176, 136, 8), (200, 168, 8), (216, 206, 7), (232, 126, 7), (254, 164, 8), (278, 200, 7), (286, 136, 7), (308, 166, 6)], "#f07a2c") + line("M90 170 H300", 2.6, "#6b5c3c")) + fan("p", 292, 172, 176, 40, 26, fur("#7a6a46"), 3)
                        + look(346, 154, 7, "#e8d8a0", INKY) + look(352, 180, 7, "#e8d8a0", INKY) + line("M390 170 C384 180 376 184 366 186", 3.4, "#4a3f28")),
    "Tub gurnard": ("crawl", .4, reef("#e0603c", [(86, 172, 9), (132, 171, 18), (200, 169, 32), (268, 168, 42), (324, 170, 40), (364, 176, 28), (394, 184, 10)], (52, 40, .85), belly="#f7e4d8", d=(34, 50, 34), a=(8, 32, 16), eye=(342, 146, 9), iris="#e8c84c", pect=None, over=shaded("pw", "M306 186 C260 176 200 196 172 236 C214 262 276 250 312 212Z", *fur("#3f78c8"), line("M300 194 L186 232 M302 204 L212 246 M304 212 L250 250", 3, "#2a549a") + spots([(220, 216, 5), (244, 230, 5), (262, 208, 5)], "#a8e0f0")) + line("M322 208 q4 22 16 30 M334 204 q8 20 20 26 M344 200 q12 16 24 20", 5, "#f0845c"))),
}
