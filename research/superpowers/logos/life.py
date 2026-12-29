"""Morph cards for Life & Biology, written to life.html. Run with python3 -B."""
from engine import *

def cross(x, y, r, t):
    return even([(x + px, y + py) for px, py in ((-t, -r), (t, -r), (t, -t), (r, -t), (r, t), (t, t), (t, r), (-t, r), (-t, t), (-r, t), (-r, -t), (-t, -t))])

def healing():
    gap = [26, 18, 9, 2, 0]                                  # a torn leaf draws itself together
    a = []
    for side in (-1, 1):
        def half(k, side=side):
            edge = [(side * (gap[k] + (gap[k] > 0) * (6 if i % 2 else -2)), -66 + i * 16) for i in range(9)]
            outer = [(side * (gap[k] + 52 * math.sin(math.pi * t) ** .8), 62 - 128 * t) for t in (i / 24 for i in range(1, 24))]
            return even(edge + outer), .3, 1.6
        a.append(half)
        for y in (-34, -6, 22):
            add(a, lambda k, side=side, y=y: (seg((side * (gap[k] + 3), y + 14), (side * (gap[k] + 34), y - 6), 1), .8, 0))
    for y in (-42, -16, 10, 36):                             # stitches of light
        add(a, lambda k, y=y: (seg((-10, y), (10, y + 6), 1.8), .9 if k == 2 else .35 if k == 3 else 0, 0))
    add(a, lambda k: (cross(0, -84, [.3, 4, 8, 11, 13][k], [.1, 1.3, 2.6, 3.6, 4][k]), 1, 0))
    for r in (30, 52, 74):
        add(a, lambda k, r=r: (circle(0, 0, r + k * 6), 0, .7 if k >= 3 else 0))
    return a

def resurrection():
    rise = [52, 34, 4, -28, -46]                             # something gets up out of the ground
    a = [lambda k: (line([(-92, 52), (92, 52)], 2), 1, 0)]
    add(a, lambda k: (dome(0, 52, 34, 12), .4, 1))
    add(a, lambda k: (diamond(0, rise[k], [3, 9, 15, 18, 19][k], 1.6), 1, 0))
    for side in (-1, 1):
        for n in range(4):                                   # wings of light open
            def feather(k, side=side, n=n):
                open_ = [0, 0, .35, .75, 1][k]
                return lens(side * 8, rise[k] - 4, -math.pi / 2 + side * (.45 + n * .4) * max(open_, .15), (62 - n * 9) * open_ + .5, (8 - n) * open_ + .2), .7 - n * .14, .8
            a.append(feather)
    add(a, lambda k: (circle(0, rise[k] - 36, 14 if k >= 3 else .1, 4 if k >= 3 else .1), 0, 1.6 if k >= 3 else 0))
    for i in range(14):
        x = -70 + (i * 37) % 141
        add(a, lambda k, x=x, i=i: (circle(x * (1 - k * .1), 66 - k * (14 + i % 5 * 5), .1 if k < 1 else 1.4 + i % 3 * .7), .8, 0))
    return a

def life_force_control():
    a = []
    for x in (-56, 56):                                      # life flows from one vessel to the other
        add(a, lambda k, x=x: (circle(x, 10, 30), 0, 1.6))
    fill = [1.0, .75, .5, .25, .08]
    add(a, lambda k: (circle(-56, 10, 26 * fill[k]), .9, 0))
    add(a, lambda k: (circle(56, 10, 26 * (1.08 - fill[k])), .9, 0))
    for n, lift in enumerate((-58, -40, 40)):
        arc_ = lambda t, lift=lift: (-56 + 112 * t, 10 + lift * math.sin(math.pi * t))
        add(a, lambda k, arc_=arc_: (line(curve(arc_), .8), .45, 0))
        for m in range(3):
            add(a, lambda k, arc_=arc_, n=n, m=m: (circle(*arc_((k * .17 + m / 3 + n * .11) % 1), 4.5 - m), .9 if 0 < k else 0, 0))
    add(a, lambda k: (dome(0, -58, 9 + k % 2 * 2, 9), .5, 1))
    add(a, lambda k: (line(curve(lambda t: (-90 + 180 * t, 72 + 7 * math.sin(t * 6 * math.pi - k * 1.5) * math.sin(math.pi * t)), 80), 1.2), .7, 0))
    return a

def age_change():
    stage = [0, 1, 2, 3, 4]                                  # seed, sprout, young tree, full tree, bare and old
    height = [6, 36, 70, 100, 96]
    crown = [.1, 8, 24, 40, 6]
    a = [lambda k: (line([(-92, 70), (92, 70)], 1.6), 1, 0)]
    add(a, lambda k: (even([(-3 - height[k] / 18, 70), (-2, 70 - height[k]), (2, 70 - height[k]), (3 + height[k] / 18, 70)]), 1, 0))
    for dx, dy, r in ((0, 0, 1.0), (-30, 16, .7), (30, 14, .72), (-14, -18, .62), (18, -16, .6)):
        add(a, lambda k, dx=dx, dy=dy, r=r: (circle(dx * min(1, crown[k] / 30), 70 - height[k] + dy * min(1, crown[k] / 30), crown[k] * r), .3, 1))
    for n, y in enumerate((.45, .62, .8)):
        for side in (-1, 1):
            add(a, lambda k, y=y, side=side, n=n: (seg((0, 70 - height[k] * y), (side * height[k] * (.42 - n * .08), 70 - height[k] * (y + .22)), 1.8), 1 if k > 1 else 0, 0))
    for i in range(12):
        x = -60 + (i * 31) % 121
        add(a, lambda k, x=x, i=i: (lens(x, -20 + (i * 23) % 80, i, 9 if k == 4 else .2, 3 if k == 4 else .1), .8 if k == 4 else 0, 0))
    for i in range(20):                                      # the years ticking round
        u = -math.pi / 2 + i * TAU / 20
        add(a, lambda k, u=u, i=i: (circle(90 * math.cos(u), -6 + 90 * math.sin(u), 2.6), 1 if i <= k * 5 else .18, 0))
    return a

def disease():
    spots = [(0, 0)] + [(34 * math.cos(u), 34 * math.sin(u)) for u in (i * TAU / 6 for i in range(6))] + \
            [(68 * math.cos(u), 68 * math.sin(u)) for u in (i * TAU / 12 + .26 for i in range(12))]
    a = []
    for i, (x, y) in enumerate(spots):                       # it spreads from cell to cell
        sick = lambda k, i=i: i < [1, 4, 7, 13, 19][k]
        add(a, lambda k, x=x, y=y, sick=sick: (circle(x, y, 14), .12, 1.2 if sick(k) else .7))
        def germ(k, x=x, y=y, sick=sick, i=i):
            r = 9 if sick(k) else 2
            return even([(x + (r if j % 2 == 0 else r * .5) * math.cos(j * math.pi / 8 + k * .4 + i),
                          y + (r if j % 2 == 0 else r * .5) * math.sin(j * math.pi / 8 + k * .4 + i)) for j in range(16)]), 1 if sick(k) else .35, 0
        a.append(germ)
    return a

def poison():
    a = []
    add(a, lambda k: (even([(-10, -20), (-10, 6), (-36, 58), (-28, 72), (28, 72), (36, 58), (10, 6), (10, -20)]), .1, 1.8))
    level = [26, 30, 34, 38, 34]
    add(a, lambda k: (even([(-level[k] * .9, 72 - level[k]), (0, 72 - level[k] + 4 * (-1) ** k), (level[k] * .9, 72 - level[k]), (30, 62), (26, 70), (-26, 70), (-30, 62)]), .85, 0))
    add(a, lambda k: (box(0, -24, 30, 7), 1, 0))
    for i in range(9):                                       # bubbles and fumes
        x = -20 + (i * 17) % 41
        add(a, lambda k, x=x, i=i: (circle(x * .7, 62 - (k * 9 + i * 5) % 30, 1.5 + i % 3), 0, .9))
    for x in (-12, 0, 12):
        def fume(k, x=x):
            high = [4, 24, 42, 60, 66][k]
            f = lambda t: (x + x * t * 2 + 13 * math.sin(t * 5 + k + x) * t, -30 - high * t)
            return line(curve(f, 50), 2.2), .65 if k else 0, 0
        a.append(fume)
    for side in (-1, 1):
        add(a, lambda k, side=side: (flame(side * 52, [-20, 0, 30, 66, 66][k], 12, [20, 22, 24, 4, 3][k]), 1, 0))
    return a

def blood():
    a = []
    beat = [1.0, 1.14, .96, 1.14, 1.0]
    add(a, lambda k: (flame(0, 30 * beat[k], 56 * beat[k], 92 * beat[k]), .35, 1.6))
    add(a, lambda k: (flame(0, 22 * beat[k], 32 * beat[k], 52 * beat[k]), 1, 0))
    for r in (46, 62):                                       # it circles at command
        add(a, lambda k, r=r: (circle(0, 0, r * beat[k]), 0, .6))
    for i in range(12):
        u = i * TAU / 12
        def drop(k, u=u, i=i):
            r, v = (54 if i % 2 else 78), u + k * (.45 if i % 2 else -.32)
            x, y = r * math.cos(v), r * math.sin(v)
            return flame(x, y + 5, 8 + i % 3, 14 + i % 3 * 2), .9, 0
        a.append(drop)
    add(a, lambda k: (line(curve(lambda t: (-92 + 184 * t, 84 - (18 * beat[k] if .42 < t < .48 else -8 if .48 < t < .54 else 0)), 90), 1.4), .9, 0))
    return a

def bone():
    grow = [.15, .45, .75, 1.0, 1.05]
    a = []
    def shaft(k, x, y, u, length, width):
        c, s = math.cos(u), math.sin(u)
        g = grow[k]
        at = lambda d, w: (x + d * c - w * s, y + d * s + w * c)
        return even([at(0, width), at(length * g * .25, width * .55), at(length * g * .75, width * .55), at(length * g, width),
                     at(length * g + 3, 0), at(length * g, -width), at(length * g * .75, -width * .55), at(length * g * .25, -width * .55), at(0, -width), at(-3, 0)])
    add(a, lambda k: (shaft(k, 0, 78, -math.pi / 2, 150, 13), .3, 1.6))
    for i, y in enumerate((-50, -26, -2, 22)):               # armour of ribs closes round
        for side in (-1, 1):
            def rib(k, y=y, side=side, i=i):
                g = min(1, max(.04, grow[k] * 1.4 - i * .14))
                pts = curve(lambda t: (side * (8 + 62 * math.sin(t * 2.3 * g) * (1 - i * .08)), y + 30 * t * t * g - 8 * math.sin(math.pi * t) * g))
                return line(pts, 4.5 - i * .5), .9, 0
            a.append(rib)
    for i in range(6):                                       # blades at the edges
        u = [-2.5, -.64, 2.9, .24, -1.9, -1.24][i]
        def blade(k, u=u):
            far = 70 + 26 * max(0, k - 2) / 2
            tip = far if k >= 2 else 70
            at = lambda r, v: (r * math.cos(v), r * math.sin(v))
            return even([at(68, u - .09), at(tip + (k >= 2) * 2, u), at(68, u + .09)]), 1 if k >= 2 else 0, 0
        a.append(blade)
    return a

def nerve_control():
    a = [lambda k: (circle(0, 0, 13), 1, 0)]
    random.seed(21)
    paths = []
    for i in range(6):
        u = i * TAU / 6 + .2
        pts = [(0, 0)]
        for n in range(1, 5):
            v = u + random.uniform(-.3, .3)
            pts.append((n * 23 * math.cos(v), n * 23 * math.sin(v)))
        paths.append(pts)
    for i, pts in enumerate(paths):
        off = lambda k, i=i: k == 3 and i % 2 == 0           # half the body is switched off
        add(a, lambda k, pts=pts, off=off: (line(pts, 1.6), .15 if off(k) else 1, 0))
        add(a, lambda k, pts=pts: (seg(pts[2], (pts[2][0] * 1.2 - pts[2][1] * .25, pts[2][1] * 1.2 + pts[2][0] * .25), .8), .8, 0))
        add(a, lambda k, pts=pts, off=off: (circle(*pts[4], 5), .15 if off(k) else 1, 1))
        def signal(k, pts=pts, i=i, off=off):
            x, y = pts[(k + i) % 4 + 1]
            return diamond(x, y, 7, 1.2), 0 if off(k) or k == 0 else 1, 0
        a.append(signal)
    add(a, lambda k: (circle(0, 0, 22 + k % 2 * 6), 0, .9))
    return a

def fertility():
    a = []
    grow = [.1, .35, .6, .85, 1.0]
    add(a, lambda k: (dome(0, 84, 88, 30), .14, 1.4))        # seeds in the earth all come up
    for i, x in enumerate((-58, -30, 0, 30, 58)):
        base = 84 - 30 * math.sqrt(max(0, 1 - (x / 88) ** 2))
        high = 120 - abs(x) * .9
        g = lambda k, i=i: grow[max(0, k - abs(i - 2) // 1 // 2)]
        add(a, lambda k, x=x, base=base, high=high, g=g: (seg((x, base), (x, base - high * g(k)), 1.8), 1, 0))
        for side in (-1, 1):
            add(a, lambda k, x=x, base=base, high=high, g=g, side=side: (lens(x, base - high * g(k) * .45, -math.pi / 2 + side * 1.1, 17 * g(k), 6 * g(k)), .55, .8))
        for j in range(5):
            u = j * TAU / 5 - math.pi / 2
            add(a, lambda k, x=x, base=base, high=high, g=g, u=u: (circle(x + 8 * math.cos(u) * (k >= 3), base - high * g(k) + 8 * math.sin(u) * (k >= 3), 6 if k >= 3 else 1), .7, 0))
        add(a, lambda k, x=x, base=base, high=high, g=g: (circle(x, base - high * g(k), 3.5), 1, 0))
    return a

def evolution():
    a = []
    for i, (x, sides, r) in enumerate(((-70, 30, 8), (-38, 3, 13), (-2, 4, 16), (36, 6, 20), (76, 8, 24))):
        def form(k, i=i, x=x, sides=sides, r=r):             # each step more complex than the last
            here = i <= k
            return poly(x if here else -70, 40 - i * 22 if here else 40, r if here else .2, sides, -math.pi / 2), .25, 1.6 if here else 0
        a.append(form)
        def inner(k, i=i, x=x, sides=sides, r=r):
            here = i <= k
            return poly(x if here else -70, 40 - i * 22 if here else 40, r * .42 if here else .2, sides if i < 4 else 4, math.pi / 4), 1 if here else 0, 0
        a.append(inner)
    add(a, lambda k: (line([(-84, 62), (86, -40)], 1.2), .5, 0))
    for i in range(16):
        x = -80 + i * 11
        add(a, lambda k, x=x, i=i: (circle(x, 80, 2.4), 1 if i < (k + 1) * 3.2 else .2, 0))
    return a

def life_creation():
    a = []
    part = [0, .3, .65, 1.0, 1.0]
    add(a, lambda k: (circle(0, 0, [6, 16, 24, 26, 26][k]), .14, 1.6))
    add(a, lambda k: (circle(0, 0, [2, 5, 8, 10, 10][k]), 1, 0))
    for i in range(24):                                      # dust gathers into a creature
        u = i * 2.4
        def mote(k, u=u, i=i):
            r = [94, 76, 56, 38, 36][k] - i % 4 * 5 * (k < 3)
            return circle(r * math.cos(u + k * .5), r * math.sin(u + k * .5), 1.2 + i % 3), .85 if k < 3 else 0, 0
        a.append(mote)
    for side in (-1, 1):
        def wing(k, side=side):
            g = max(.02, part[k] - .3) / .7
            flap = -.35 if k == 4 else .15
            return lens(side * 18, -4, math.pi / 2 - side * (math.pi / 2 + flap), 70 * g, 26 * g), .4, 1.2
        a.append(wing)
        add(a, lambda k, side=side: (line(curve(lambda t: (side * (6 + 26 * t * part[k]), -20 - 34 * t * part[k] + 10 * t * t)), 1.4), 1, 0))
        add(a, lambda k, side=side: (circle(side * (6 + 26 * part[k]), -20 - 34 * part[k] + 10, 4 * part[k] + .1), 1, 0))
    add(a, lambda k: (flame(0, 24 + 40 * part[k], 14 * part[k] + .2, 40 * part[k] + .2), .8, 0))
    return a

def animal_control():
    def paw(x, y, s):
        return [circle(x, y + 5 * s, 9 * s, 7.5 * s)] + [circle(x + dx * s, y + dy * s, 3.6 * s) for dx, dy in ((-10, -5), (-4, -11), (4, -11), (10, -5))]
    a = [lambda k: (circle(0, 0, 13), 1, 0)]
    for i in range(3):                                       # the call goes out
        add(a, lambda k, i=i: (circle(0, 0, 24 + i * 16 + k % 2 * 7), 0, 1.4 - i * .4))
    starts = [(-88, -78), (88, -68), (-84, 80), (88, 76)]
    for n, (x, y) in enumerate(starts):                      # tracks come in from every side
        for step in range(3):
            f = .2 + step * .26
            for j in range(5):
                def pad(k, x=x, y=y, f=f, step=step, j=j):
                    seen = k > step
                    return paw(x * (1 - f * .55), y * (1 - f * .55), .75 + step * .1)[j], 1 - (2 - step) * .2 if seen else 0, 0
                a.append(pad)
    return a

SCENES = {"Healing": healing, "Resurrection": resurrection, "Life-force control": life_force_control, "Age change": age_change,
          "Disease": disease, "Poison": poison, "Blood": blood, "Bone": bone, "Nerve control": nerve_control, "Fertility": fertility,
          "Evolution": evolution, "Life creation": life_creation, "Animal control": animal_control}

build("Life & Biology", "life", COLORS[4], SCENES)
