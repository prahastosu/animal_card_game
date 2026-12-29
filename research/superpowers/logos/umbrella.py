"""Morph cards for Umbrella Powers, written to umbrella.html. Run with python3 -B."""
from engine import *

def reality_warping():
    warp = [0, .35, .8, 1.0, .6]                             # the grid of the world bends, and what stands on it changes
    a = []
    def bend(x, y, k):
        r = math.hypot(x, y)
        t = warp[k] * 1.5 * max(0, 1 - r / 100)
        return (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t))
    for c in (-64, -32, 0, 32, 64):
        add(a, lambda k, c=c: (line([bend(c, -80 + 4 * i, k) for i in range(41)], 1), .55, 0))
        add(a, lambda k, c=c: (line([bend(-80 + 4 * i, c, k) for i in range(41)], 1), .55, 0))
    for n, (x, y) in enumerate(((-48, -48), (48, -48), (-48, 48), (48, 48), (0, 0))):
        sides = [[4, 3, 20, 6, 4], [20, 4, 3, 5, 20], [3, 6, 4, 20, 3], [6, 20, 5, 3, 6], [4, 4, 6, 3, 20]][n]
        add(a, lambda k, x=x, y=y, sides=sides, n=n: (poly(*bend(x, y, k), 13 + (8 if n == 4 else 0), sides[k], -math.pi / 2 + warp[k] * 2), .9, 0))
    return a

def omniscience():
    a = [lambda k: (even([(0, -6), (-22, -18), (-48, -14), (-48, 26), (-22, 22), (0, 34)]), .15, 1.6),
         lambda k: (even([(0, -6), (22, -18), (48, -14), (48, 26), (22, 22), (0, 34)]), .15, 1.6)]
    for i in range(3):
        for side in (-1, 1):
            add(a, lambda k, i=i, side=side: (seg((side * 8, -2 + i * 9), (side * 40, -5 + i * 9), 1), .7, 0))
    for i in range(36):                                      # every fact there is, lit at once
        ring = i % 2
        u = i * TAU / 36
        r = 70 + ring * 18
        lit = lambda k, i=i: k >= 3 or (i * 7) % 36 < k * 11
        add(a, lambda k, u=u, r=r, lit=lit: (circle(r * math.cos(u), r * math.sin(u), 4 if lit(k) else 1.4), 1 if lit(k) else .25, 0))
        if i % 3 == 0:
            add(a, lambda k, u=u, r=r, lit=lit: (seg((46 * math.cos(u), 46 * math.sin(u)), ((r - 7) * math.cos(u), (r - 7) * math.sin(u)), .6), .6 if lit(k) else 0, 0))
    add(a, lambda k: (diamond(0, -38, 9 if k >= 3 else 2, 1.5), 1, 0))
    return a

def matter_manipulation():
    # the same grains become a house, a tree, a key, a cup
    def spread(pts, n=36):
        ends = list(zip(pts, pts[1:]))
        sizes = [math.dist(p, q) for p, q in ends]
        out = []
        for i in range(n):
            d = (i + .5) * sum(sizes) / n
            for (p, q), s in zip(ends, sizes):
                if d <= s:
                    out.append((p[0] + (q[0] - p[0]) * d / s, p[1] + (q[1] - p[1]) * d / s))
                    break
                d -= s
        return out
    heap = [(-72 + (i % 9) * 18 + (i // 9) * 9, 62 - (i // 9) * 17) for i in range(36)]
    house = spread([(-48, 62), (-48, -8), (-64, -8), (0, -68), (64, -8), (48, -8), (48, 62), (12, 62), (12, 22), (-12, 22), (-12, 62), (-48, 62)])
    tree = spread([(-8, 70), (-8, 28), (-52, 28), (-24, -6), (-42, -6), (0, -72), (42, -6), (24, -6), (52, 28), (8, 28), (8, 70), (-8, 70)])
    key = spread([(-20, -4), (60, -4), (60, 26), (46, 26), (46, 10), (34, 10), (34, 22), (20, 22), (20, 10), (-20, 10), (-34, 28), (-60, 28), (-74, 3), (-60, -22), (-34, -22), (-20, -4)])
    shapes = [heap, house, tree, key, house]
    a = []
    for i in range(36):
        add(a, lambda k, i=i: (circle(*shapes[k][i], 6.5), .35 + (i % 3) * .3, .9))
    return a

def energy_manipulation():
    a = [lambda k: (circle(-74, 0, 12), 1, 0), lambda k: (circle(74, 0, 12), 0, 2)]
    def form(k, t, phase):
        x = -60 + 120 * t
        env = math.sin(math.pi * t)
        if k == 1:
            return x, 34 * env * math.sin(t * 4 * math.pi + phase)
        if k == 2:
            saw = abs((t * 7 + phase) % 2 - 1) * 2 - 1
            return x, 38 * env * saw
        if k == 3:
            return x + 16 * env * math.cos(t * 9 * math.pi + phase), 34 * env * math.sin(t * 9 * math.pi + phase)
        if k == 4:
            return x, 52 * env * math.sin(phase)
        return x, 6 * env * math.sin(phase)
    for n in range(5):                                       # one stream, any form
        add(a, lambda k, n=n: (line([form(k, i / 120, n * 1.26) for i in range(121)], 1.6), 1 - n * .14, 0))
    for r in (20, 30):
        add(a, lambda k, r=r: (circle(-74, 0, r + (k % 2) * 4), 0, .8))
        add(a, lambda k, r=r: (circle(74, 0, r - (k % 2) * 4), 0, .8 if k >= 3 else 0))
    return a

def biological_manipulation():
    wide = [30, 30, 46, 22, 30]                              # the coil of life is twisted and rewritten
    turns = [1.5, 1.8, 2.2, 3.0, 1.5]
    a = []
    x = lambda k, t, side: side * wide[k] * math.cos(t * turns[k] * TAU)
    for side in (-1, 1):
        add(a, lambda k, side=side: (line([(x(k, i / 80, side), -84 + 168 * i / 80) for i in range(81)], 4), 1 if side > 0 else .55, 0))
    for n in range(11):
        t = (n + .5) / 11
        add(a, lambda k, t=t: (seg((x(k, t, -1), -84 + 168 * t), (x(k, t, 1), -84 + 168 * t), 1.6), .55, 0))
        add(a, lambda k, t=t, n=n: (circle(0, -84 + 168 * t, 5 if k >= 2 and n % 3 == 0 else 1.6), 1, 0))
    for side in (-1, 1):
        for y in (-40, 40):
            add(a, lambda k, side=side, y=y: (lens(side * (wide[k] + 14), y, 0 if side > 0 else math.pi, 26 if k in (2, 3) else .5, 10 if k in (2, 3) else .2), .4, 1 if k in (2, 3) else 0))
    return a

def space_manipulation():
    fold = [0, .3, .65, 1.0, 1.0]                            # a strip of space curls round until its far ends touch
    a = []
    def bend(x, y, k):
        f = fold[k]
        if not f:
            return (x, y)
        curve_ = f * .93 * math.pi / 84
        r = 1 / curve_
        grow = 1 + .5 * f
        return (grow * (r - y) * math.sin(x * curve_), grow * (r - (r - y) * math.cos(x * curve_) - r * f))
    for y in (-15, -5, 5, 15):
        add(a, lambda k, y=y: (line([bend(-84 + 4.2 * i, y, k) for i in range(41)], 1), .7, 0))
    for x in range(-84, 85, 21):
        add(a, lambda k, x=x: (line([bend(x, -15 + 3 * i, k) for i in range(11)], 1), .7, 0))
    for side, sides in ((-1, 3), (1, 4)):
        add(a, lambda k, side=side, sides=sides: (poly(*bend(side * 84, 0, k), 11, sides, -math.pi / 2), 1, 0))
    for r, al in ((24, 2), (34, 1)):                         # they are now one step apart
        add(a, lambda k, r=r, al=al: (circle(0, bend(84, 0, k)[1], r if k >= 3 else 3), 0, al if k >= 3 else 0))
    return a

def psionics():
    # one mind reads another, lifts things, sees afar and shields itself
    on = [0, 1, 2, 3, 4]
    a = [lambda k: (head(-4, 40, .85), .9, .3)]
    add(a, lambda k: (diamond(-6, 26, 7, 1.3), 1, 0))
    add(a, lambda k: (head(70, 4, .42, -1) if on[k] >= 1 else circle(70, 4, .2), .85 if on[k] >= 1 else 0, .3 if on[k] >= 1 else 0))     # reads another
    for n in (1, 2, 3):
        add(a, lambda k, n=n: (sector(-6, 26, 20 + n * 11, 22 + n * 11, -.75, .15) if on[k] >= 1 else circle(-6, 26, .2), .9 if on[k] >= 1 else 0, 0))
    for i, (x, sides) in enumerate(((-72, 4), (-54, 3))):            # lifts things
        add(a, lambda k, x=x, sides=sides, i=i: (poly(x, 62 - min(k, 3) * (20 + i * 12), 12, sides, k * .5), .5 if on[k] >= 2 else .2, 1.4))
    add(a, lambda k: (lens(-24, -66, 0, 40, 14 if on[k] >= 3 else .3), .15 if on[k] >= 3 else 0, 1.6 if on[k] >= 3 else 0))       # sees afar
    add(a, lambda k: (circle(-4, -66, 6 if on[k] >= 3 else .2), 1, 0))
    add(a, lambda k: (circle(-4, 14, 90 if on[k] >= 4 else 4), 0, 2 if on[k] >= 4 else 0))   # shields itself
    return a

def magic():
    # a wand traces a star in a circle, throwing sparks, and the sign wakes
    drawn = [.2, .45, .75, 1.0, 1.0]
    pts = [(52 * math.cos(-math.pi / 2 + i * 4 * math.pi / 5), -18 + 52 * math.sin(-math.pi / 2 + i * 4 * math.pi / 5)) for i in range(6)]
    def tip(k):
        t = drawn[k] * 5
        i = min(4, int(t))
        return tuple(pts[i][n] + (pts[i + 1][n] - pts[i][n]) * (t - i) for n in (0, 1))
    a = [lambda k: (circle(0, -18, 64), .12 if k >= 3 else .03, 2)]
    for i in range(5):
        add(a, lambda k, i=i: (seg(pts[i], pts[i + 1], 2.6), 1 if drawn[k] * 5 >= i + 1 else .18, 0))
    add(a, lambda k: (seg(tip(k), (tip(k)[0] * .4 + 46, tip(k)[1] * .4 + 76), 7), 1, 0))
    add(a, lambda k: (diamond(*tip(k), 11, 1.3), 1, 0))
    for i in range(10):
        u = i * 2.4
        add(a, lambda k, u=u, i=i: (diamond(tip(k)[0] + (14 + i * 3) * math.cos(u + k), tip(k)[1] + (14 + i * 3) * math.sin(u + k), 2.5 + i % 3 if k < 3 else .2, 1.8), .9 if k < 3 else 0, 0))
    for i in range(14):
        u = i * TAU / 14
        add(a, lambda k, u=u, i=i: (diamond((78 + i % 2 * 10) * math.cos(u), -18 + (78 + i % 2 * 10) * math.sin(u), 4 + i % 3 if k >= 3 else .2, 1.7), .9, 0))
    return a

def concept_manipulation():
    # love, order, luck: ideas held up and reshaped like clay
    def idea(k, x, y, start):
        which = (start + (k in (2, 3)) + (k == 4) * 2) % 3
        if which == 0:
            return even([(x + 1.15 * 16 * math.sin(t) ** 3, y - 1.15 * (13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t))) for t in (TAU * i / 60 for i in range(60))])
        if which == 1:
            return box(x, y, 30, 30)
        return even([(x + (20 * abs(math.cos(2 * t)) ** .45 + 3) * math.cos(t), y + (20 * abs(math.cos(2 * t)) ** .45 + 3) * math.sin(t)) for t in (TAU * i / 80 + math.pi / 4 for i in range(80))])
    a = [lambda k: (box(0, -72, 120, 8), 1, 0)]
    for n, x in enumerate((-56, 0, 56)):
        y = lambda k, n=n: 20 + [0, -12, 8, -6, 0][(k + n) % 5]
        add(a, lambda k, x=x, y=y: (seg((x * .75, -68), (x, y(k) - 26), .7), .8, 0))
        add(a, lambda k, x=x, y=y: (circle(x, y(k), 27), .05, 1.2))
        add(a, lambda k, x=x, y=y, n=n: (idea(k, x, y(k), n), .9, 0))
    add(a, lambda k: (line(curve(lambda t: (-80 + 160 * t, 72 + 5 * math.sin(t * 6 * math.pi + k))), 1), .6, 0))
    return a

def power_creation():
    # out of loose sparks a power nobody has seen is forged, big and bright
    made = [.25, .45, .75, 1.0, 1.08]
    a = []
    for r, inner, n, al, turn in ((60, .72, 9, .15, 0), (42, .45, 5, .5, .6), (20, .5, 3, 1, 0)):
        add(a, lambda k, r=r, inner=inner, n=n, al=al, turn=turn: (even([(made[k] * (r if i % 2 == 0 else r * inner) * math.cos(turn + i * math.pi / n + k * .3),
                                                                          -12 + made[k] * (r if i % 2 == 0 else r * inner) * math.sin(turn + i * math.pi / n + k * .3)) for i in range(n * 2)]), al, 1.4 if al < 1 else 0))
    for i in range(24):
        u = i * 2.4
        add(a, lambda k, u=u, i=i: (diamond(([90, 72, 56, 76, 82][k] - i % 3 * 5) * math.cos(u + k * .8), -12 + ([90, 72, 56, 76, 82][k] - i % 3 * 5) * math.sin(u + k * .8), 2 + i % 3, 1.6), .9, 0))
    for x, sides in ((-60, 3), (-20, 4), (20, 20), (60, 6)):         # the old, ordinary ones
        add(a, lambda k, x=x, sides=sides: (poly(x, 84, 10, sides, -math.pi / 2), .2, 1.2))
    return a

SCENES = {"Reality warping": reality_warping, "Omniscience": omniscience, "Matter manipulation": matter_manipulation,
          "Energy manipulation": energy_manipulation, "Biological manipulation": biological_manipulation,
          "Space manipulation": space_manipulation, "Psionics": psionics, "Magic": magic,
          "Concept manipulation": concept_manipulation, "Power creation": power_creation}

build("Umbrella Powers", "umbrella", COLORS[12], SCENES)
