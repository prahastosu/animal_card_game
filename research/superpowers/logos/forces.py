"""Morph cards for Forces & Energy, written to forces.html. Run with python3 -B."""
from engine import *

# ---- extra shapes ----------------------------------------------------------
def box(x, y, w, h, turn=0):
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return even([(x + dx * c - dy * s, y + dx * s + dy * c) for dx, dy in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))])

def line(pts, w=1.3):
    """An open stroke as a thin ribbon."""
    return even(list(pts) + [(x + w * .6, y + w) for x, y in reversed(pts)])

def curve(f, steps=40):
    return [f(i / steps) for i in range(steps + 1)]

def seg(a, b, w=1.3):
    return line(curve(lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), 8), w)

def poly(x, y, r, sides, turn=0.0):
    return even([(x + r * math.cos(turn + TAU * i / sides), y + r * math.sin(turn + TAU * i / sides)) for i in range(sides)])

def sector(x, y, r0, r1, a0, a1):
    """A slice of a ring."""
    a = [a0 + (a1 - a0) * i / 16 for i in range(17)]
    return even([(x + r1 * math.cos(t), y + r1 * math.sin(t)) for t in a] + [(x + r0 * math.cos(t), y + r0 * math.sin(t)) for t in reversed(a)])

def add(actors, make):
    actors.append(make)

def each(actors, items, make):
    """One actor for each item; make(k, *item)."""
    for item in items:
        actors.append(lambda k, item=item: make(k, *item))

# ---- scenes ----------------------------------------------------------------
def lightning():
    main = [(2, -50), (-14, -12), (4, -14), (-18, 30), (-2, 26), (-10, 80)]
    forks = ([(-14, -12), (-42, 6), (-36, 14), (-60, 40)], [(4, -14), (30, 4), (24, 14), (52, 36)], [(-18, 30), (-32, 50), (-28, 58), (-44, 76)])
    reach = [0, .45, 1, 1, .6]
    a = []
    each(a, [(-34, -62, 24, .35), (0, -70, 32, .5), (34, -60, 22, .35), (-10, -56, 26, .25), (18, -54, 20, .25)],
         lambda k, x, y, r, al: (circle(x, y, r + (k == 2) * 2), al, .8))
    def grown(pts, t):
        n = max(2, int(round(len(pts) * t)))
        return pts[:n] + [pts[n - 1]] * (len(pts) - n)
    add(a, lambda k: (line(grown(main, reach[k]), [.1, 1.5, 5, 3, 1][k]), 1 if k else 0, 0))
    for f in forks:
        add(a, lambda k, f=f: (line(grown(f, reach[k]), [.1, .6, 2, 1.4, .5][k]), .9 if k > 1 else 0, 0))
    add(a, lambda k: (line([(-84, 82), (84, 82)], 1.4), .7, 0))
    for i in range(9):
        u = math.pi + (i + .5) * math.pi / 9
        add(a, lambda k, u=u: (seg((-10 + 8 * math.cos(u), 81 + 6 * math.sin(u)),
                                   (-10 + (34 if k == 2 else 48) * math.cos(u), 81 + (24 if k == 2 else 34) * math.sin(u)), 1.2), .9 if k in (2, 3) else 0, 0))
    return a

def magnetism():
    pull = [0, .25, .6, .9, 1.0]
    a = []
    add(a, lambda k: (even([(34 * math.cos(math.pi * i / 30), 44 + 40 * math.sin(math.pi * i / 30)) for i in range(31)]
                           + [(-34, 6), (-16, 6)] + [(16 * math.cos(math.pi - math.pi * i / 30), 44 + 20 * math.sin(math.pi - math.pi * i / 30)) for i in range(31)]
                           + [(16, 6), (34, 6)]), .9, 0))
    each(a, [(-25,), (25,)], lambda k, x: (box(x, 0, 18, 6), .4, .8))
    for r in (24, 40, 58, 76):                               # field lines arching from pole to pole
        add(a, lambda k, r=r: (line(curve(lambda t: (-25 * math.cos(math.pi * t) * (1 + r / 60 * math.sin(math.pi * t)), -6 - r * math.sin(math.pi * t))), .9), min(1, .15 + pull[k]), 0))
    for i in range(22):                                      # filings drawn onto the field
        x, y = random.uniform(-88, 88), random.uniform(-90, -20)
        u, r, spin = (i % 11 + .5) / 11, (24, 40, 58, 76)[i % 4], random.uniform(0, 180)
        tx, ty = -25 * math.cos(math.pi * u) * (1 + r / 60 * math.sin(math.pi * u)), -6 - r * math.sin(math.pi * u)
        add(a, lambda k, x=x, y=y, tx=tx, ty=ty, u=u, spin=spin:
            (box(x + (tx - x) * pull[k], y + (ty - y) * pull[k], 9, 2.4, spin + (-90 + 180 * u - spin) * pull[k]), .95, 0))
    return a

def light():
    a = []
    prism = [(-2, -46), (38, 26), (-42, 26)]
    add(a, lambda k: (even(prism), .12, 1.4))
    add(a, lambda k: (even([(-2, -30), (24, 18), (-28, 18)]), .08, .6))
    reach = [.05, .3, 1, 1, 1]
    add(a, lambda k: (seg((-96, 18), (-96 + 76 * min(1, reach[k] * 3), -8 - (k - 2) * .6), 3), 1, 0))
    for i in range(7):                                       # the fan of split light
        end = (96, -30 + i * 14)
        add(a, lambda k, end=end, i=i: (even([(18, -8), (18 + (end[0] - 18) * reach[k], -8 + (end[1] - 5 + (k % 2) * 3 + 8) * reach[k]),
                                              (18 + (end[0] - 18) * reach[k], -8 + (end[1] + 5 + 8) * reach[k])]), 1 - i * .13, 0))
    each(a, [(-70, -50), (-40, -72), (44, -62), (70, 58), (10, 62), (-60, 62)],
         lambda k, x, y: (poly(x, y, 0.1 if k < 2 else 3 + (k + int(x)) % 3 * 2, 4), .8, 0))
    return a

def darkness():
    cover = [-86, -44, -16, -4, 0]
    a = []
    add(a, lambda k: (circle(0, 0, 42), .25, 1.2))
    for i in range(24):                                      # rays die as the shadow arrives
        u = i * TAU / 24
        add(a, lambda k, u=u, i=i: (seg((50 * math.cos(u), 50 * math.sin(u)),
                                        ((50 + (34 if i % 2 else 20) * [1, .8, .45, .25, .5 if i % 2 == 0 else .2][k]) * math.cos(u),
                                         (50 + (34 if i % 2 else 20) * [1, .8, .45, .25, .5 if i % 2 == 0 else .2][k]) * math.sin(u)), 1), .9 - k * .12, 0))
    add(a, lambda k: (circle(cover[k], cover[k] * .25, 41), 1, 0))
    for j in range(7):                                       # tendrils spreading from it
        u = j * TAU / 7 + .3
        def tendril(k, u=u, j=j):
            far = 40 + [0, 0, 14, 32, 52][k]
            f = lambda t: ((40 + (far - 40) * t) * math.cos(u + .5 * math.sin(t * 4 + j + k) * t), (40 + (far - 40) * t) * math.sin(u + .5 * math.sin(t * 4 + j + k) * t))
            return line(curve(f), 2.2), .8 if k > 1 else 0, 0
        a.append(tendril)
    return a

def vibration():
    amp = [.5, 4, 9, 6, 3]
    a = []
    def prong(side):
        return lambda k: (line(curve(lambda t: (side * (13 + amp[k] * (-1) ** k * (1 - t) ** 2), -72 + 92 * t)), 4.5), 1, 0)
    a.append(prong(-1))
    a.append(prong(1))
    add(a, lambda k: (line(curve(lambda t: (13 * math.cos(math.pi * (1 - t)), 20 + 13 * math.sin(math.pi * t))), 4.5), 1, 0))
    add(a, lambda k: (box(0, 55, 6, 40), 1, 0))
    add(a, lambda k: (circle(0, 80, 6), 1, 0))
    for j in range(4):                                       # sound leaving both sides
        for side in (0, math.pi):
            def wave(k, j=j, side=side):
                r = 26 + j * 17 + (k % 2) * 6
                shown = k >= 1 and j < k + 1
                return sector(0, -36, r, r + 2.4 - j * .4, side - .62, side + .62), (1 - j * .2) if shown else 0, 0
            a.append(wave)
    for side in (-1, 1):
        add(a, lambda k, side=side: (line(curve(lambda t: (side * (24 + 68 * t), 48 + amp[k] * 1.4 * math.sin(t * 5 * TAU + k * 2) * math.sin(math.pi * t)), 80), 1), .8, 0))
    return a

def radiation():
    beat = [.9, 1.0, 1.1, 1.0, 1.08]
    a = []
    add(a, lambda k: (circle(0, 0, 11 * beat[k]), 1, 0))
    for i in range(3):
        u = -math.pi / 2 + i * TAU / 3
        add(a, lambda k, u=u: (sector(0, 0, 18, 44 * beat[k], u - math.pi / 6, u + math.pi / 6), .85, 0))
    each(a, [(52, .7), (64, .4)], lambda k, r, al: (circle(0, 0, r * beat[k]), 0, al))
    for i in range(6):                                       # wave-like rays between the blades
        u = -math.pi / 2 + i * TAU / 6 + TAU / 12
        def ray(k, u=u):
            far = [56, 68, 84, 94, 94][k]
            f = lambda t: (((20 + (far - 20) * t) * math.cos(u) - 5 * math.sin(t * 4 * TAU - k * 2) * math.sin(u)),
                           ((20 + (far - 20) * t) * math.sin(u) + 5 * math.sin(t * 4 * TAU - k * 2) * math.cos(u)))
            return line(curve(f, 60), 1), .7 if k else 0, 0
        a.append(ray)
    for i in range(18):
        u = i * 2.4
        add(a, lambda k, u=u, i=i: (circle((30 + (k * 17 + i * 11) % 66) * math.cos(u), (30 + (k * 17 + i * 11) % 66) * math.sin(u), 1.2 + i % 3 * .7), .9 if k > 1 else 0, 0))
    return a

def kinetic_control():
    # it flies in, stops dead, turns, and goes back where it came from
    place = [(-58, 0, 0), (-10, 0, 0), (18, 0, 0), (8, 0, 180), (-52, 0, 180)]
    def turned(k, pts):
        x, y, t = place[k]
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        return even([(x + px * c - py * s, y + px * s + py * c) for px, py in pts])
    a = []
    add(a, lambda k: (turned(k, [(-34, -2), (22, -2), (22, 2), (-34, 2)]), 1, 0))
    add(a, lambda k: (turned(k, [(20, -11), (44, 0), (20, 11), (25, 0)]), 1, 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (turned(k, [(-44, side * 13), (-26, side * 2), (-16, side * 2), (-34, side * 13)]), .7, 0))
    for i, y in enumerate((-22, -10, 14, 26)):               # its path, behind it
        def trail(k, y=y, i=i):
            x, back = place[k][0], -1 if place[k][2] else 1
            long = [34, 54, .5, .5, 58][k]
            return seg((x - back * (46 + i % 2 * 8), y), (x - back * (46 + i % 2 * 8 + long), y), 1.2), .6 if long > 1 else 0, 0
        a.append(trail)
    for i, r in enumerate((34, 48, 62, 76)):                 # the grip that holds it
        add(a, lambda k, r=r, i=i: (circle(12, 0, r if k in (2, 3) else 4), 0, (1.4 - i * .25) if k in (2, 3) else 0))
    for i in range(10):
        u = i * TAU / 10
        add(a, lambda k, u=u: (poly(12 + 55 * math.cos(u + k * .5), 55 * math.sin(u + k * .5), 3 if k in (2, 3) else .1, 4), .9, 0))
    return a

def friction():
    at = [-66, -18, 22, 36, 36]
    a = []
    add(a, lambda k: (line([(-94, 36), (-4, 36)], 2), .9, 0))                     # smooth: it glides
    add(a, lambda k: (line([(-4 + i * 7, 36 - (i % 2) * 6) for i in range(15)], 2), .9, 0))   # rough: it grips
    add(a, lambda k: (box(at[k], 18 - (k == 2) * 3, 34, 30, [0, 0, -6, 0, 0][k]), .35, 1.6))
    add(a, lambda k: (box(at[k], 18 - (k == 2) * 3, 16, 12, [0, 0, -6, 0, 0][k]), 1, 0))
    for i, y in enumerate((6, 16, 26)):
        add(a, lambda k, y=y, i=i: (seg((at[k] - 24, y), (at[k] - 24 - [6, 40, 30, 8, .5][k] - i * 4, y), 1.3), .7 if k < 3 else 0, 0))
    for i in range(14):                                      # heat and sparks where it bites
        u = -math.pi * (i + .5) / 14
        def spark(k, u=u, i=i):
            near, far = 6, [6.5, 8, 30 + i % 3 * 9, 22 + i % 4 * 6, 10][k]
            cx = at[k] + 16
            return seg((cx + near * math.cos(u), 34 + near * math.sin(u)), (cx + far * math.cos(u), 34 + far * math.sin(u)), 1.4), .9 if k in (2, 3) else 0, 0
        a.append(spark)
    for x in (16, 36, 56):
        add(a, lambda k, x=x: (line(curve(lambda t: (x + 5 * math.sin(t * TAU + k + x), -6 - 34 * t)), 1), .5 if k > 2 else 0, 0))
    for y, al in ((48, .5), (60, .3)):
        add(a, lambda k, y=y, al=al: (line([(-80, y), (80, y)], 1), al, 0))
    return a

def explosion():
    a = []
    core = [6, 17, 26, 14, 5]
    add(a, lambda k: (circle(0, 0, core[k]), 1, 0))
    add(a, lambda k: (poly(0, 0, core[k] * 1.9, 12, k * .2), .25, 0))
    for r0, al in ((1.0, 1.4), (.74, .9), (.5, .6)):         # the shock wave
        add(a, lambda k, r0=r0, al=al: (circle(0, 0, max(1, [2, 8, 46, 78, 96][k] * r0)), 0, al if k > 1 else 0))
    for i in range(26):
        u, far, size = i * TAU / 26 + random.uniform(-.1, .1), random.uniform(.55, 1.0), random.uniform(5, 13)
        def shard(k, u=u, far=far, size=size, i=i):
            r = [4, 14, 48, 74, 90][k] * far
            s = size * [.3, .8, 1, .7, .25][k]
            at = lambda d, w: (d * math.cos(u) - w * math.sin(u), d * math.sin(u) + w * math.cos(u))
            return even([at(r + s, 0), at(r - s * .6, s * .35), at(r - s * .6, -s * .35)]), .95 if i % 3 else .55, 0
        a.append(shard)
    return a

def telekinesis():
    lift = [0, 30, 70, 96, 86]
    a = []
    eye = lambda h: [(x, 66 - h * math.sin(math.pi * (x + 34) / 68)) for x in range(-34, 35, 4)]
    open_ = [2, 14, 20, 20, 18]
    add(a, lambda k: (even(eye(open_[k]) + [(x, 132 - y) for x, y in reversed(eye(open_[k]))][1:-1]), .08, 1.3))
    add(a, lambda k: (circle(0, 66, min(11, open_[k] * .6)), .25, 1.2))
    add(a, lambda k: (circle(0, 66, min(5, open_[k] * .3)), 1, 0))
    things = [(-52, 22, 4, 0), (-16, 30, 6, 1), (20, 26, 3, 2), (56, 24, 5, 3)]
    for x, size, sides, i in things:                         # things rise and turn
        def thing(k, x=x, size=size, sides=sides, i=i):
            y = 26 - lift[k] * (.7 + .14 * ((i * 3) % 4))
            return poly(x, y, size * .62, sides, k * .5 * (1 if i % 2 else -1) + i), .35, 1.3
        a.append(thing)
        add(a, lambda k, x=x, i=i: (seg((x * .25, 46), (x, 40 - lift[k] * (.7 + .14 * ((i * 3) % 4))), .6), .45 if k else 0, 0))
    add(a, lambda k: (line([(-84, 42), (-38, 42)], 1.2), .6, 0))
    add(a, lambda k: (line([(38, 42), (84, 42)], 1.2), .6, 0))
    return a

def force_field():
    r = 68
    def arc_(rr, a0=math.pi, a1=TAU, n=30):
        return [(rr * math.cos(a0 + (a1 - a0) * i / n), 56 + rr * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    up = [.05, .6, 1.0, 1.04, 1.0]
    a = []
    add(a, lambda k: (even(arc_(r * up[k])), .12, 1.6))
    for f in (.34, .68):
        add(a, lambda k, f=f: (line([(x * f, y) for x, y in arc_(r * up[k])], .7), .5, 0))
    for rr in (.45, .75):
        add(a, lambda k, rr=rr: (line(arc_(r * up[k] * rr), .7), .5, 0))
    add(a, lambda k: (line([(-92, 56), (92, 56)], 1.6), .9, 0))
    add(a, lambda k: (diamond(0, 40, 11, 1.4), 1, 0))        # what is being protected
    shots = [(-1, -.95), (1, -.62), (-1, -.3), (1, -1.25)]
    for i, (side, high) in enumerate(shots):                 # thrown things glance off
        u = -math.pi / 2 + side * (math.pi / 2 + high) if side > 0 else -math.pi / 2 - (math.pi / 2 + high)
        hit = (r * math.cos(u), 56 + r * math.sin(u))
        def shot(k, u=u, i=i):
            d = [r + 44, r + 24, r + 6, r + 6 if i % 2 else r + 26, r + 46][k]
            turn = u if k < 3 else u + .28
            return diamond(d * math.cos(turn), 56 + d * math.sin(turn), 5, 1.2), 1 if k < 4 else .4, 0
        a.append(shot)
        for n in (1, 2):
            add(a, lambda k, u=u, hit=hit, n=n: (sector(hit[0], hit[1], n * 7, n * 7 + 1.6, u - 1.1, u + 1.1), (1 - n * .3) if k in (2, 3) else 0, 0))
    return a

SCENES = {"Lightning": lightning, "Magnetism": magnetism, "Light": light, "Darkness": darkness, "Vibration": vibration,
          "Gravity": gravity, "Radiation": radiation, "Kinetic control": kinetic_control, "Friction": friction,
          "Explosion": explosion, "Telekinesis": telekinesis, "Force field": force_field}

build("Forces & Energy", "forces", "#1f5fa8", SCENES)
