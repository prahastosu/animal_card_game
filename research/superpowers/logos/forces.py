"""Morph cards for Forces & Energy, written to forces.html. Run with python3 -B."""
from engine import *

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
    # nails, a ring and a cog fly to the magnet
    pull = [0, .2, .5, .8, 1.0]
    a = []
    add(a, lambda k: (even([(34 * math.cos(math.pi * i / 30), 44 + 40 * math.sin(math.pi * i / 30)) for i in range(31)]
                           + [(-34, 6), (-16, 6)] + [(16 * math.cos(math.pi - math.pi * i / 30), 44 + 20 * math.sin(math.pi - math.pi * i / 30)) for i in range(31)]
                           + [(16, 6), (34, 6)]), .9, 0))
    each(a, [(-25,), (25,)], lambda k, x: (box(x, 0, 18, 6), .4, .8))
    at = lambda k, x, y, tx, ty: (x + (tx - x) * pull[k], y + (ty - y) * pull[k])
    for x, y, tx, ty, spin in ((-78, -70, -30, -18, 60), (74, -62, 27, -20, -50), (-82, -10, -38, 6, 100)):      # nails
        def nail(k, x=x, y=y, tx=tx, ty=ty, spin=spin):
            cx, cy = at(k, x, y, tx, ty)
            u = math.radians(spin * (1 - pull[k]) - 90)
            c, s = math.cos(u), math.sin(u)
            return even([(cx + px * c - py * s, cy + px * s + py * c) for px, py in ((-16, -2), (12, -2), (12, -7), (16, -7), (16, 7), (12, 7), (12, 2), (-16, 2), (-22, 0))]), 1, 0
        a.append(nail)
    add(a, lambda k: (circle(*at(k, 6, -84, 0, -34), 11), 0, 4))
    add(a, lambda k: (even([(at(k, 78, 4, 40, 4)[0] + (13 if i % 2 else 9) * math.cos(TAU * i / 16 + k), at(k, 78, 4, 40, 4)[1] + (13 if i % 2 else 9) * math.sin(TAU * i / 16 + k)) for i in range(16)]), .5, 1.4))
    for r in (26, 44, 62):
        add(a, lambda k, r=r: (line(curve(lambda t: (-25 * math.cos(math.pi * t) * (1 + r / 60 * math.sin(math.pi * t)), -6 - r * math.sin(math.pi * t))), .8), .2 + .5 * pull[k], 0))
    return a

def light():
    # loose rays are bent at will and gathered into one hard beam
    focus = [0, .15, .5, 1.0, 1.0]
    a = [lambda k: (circle(-56, 0, [10, 17, 19, 21, 21][k]), 1, 0)]
    for i in range(12):
        u = i * TAU / 12
        def ray(k, u=u):
            start = (-56 + 24 * math.cos(u), 24 * math.sin(u))
            loose = (-56 + 50 * math.cos(u), 50 * math.sin(u))
            end = [loose[n] + ((64, 0)[n] - loose[n]) * focus[k] for n in (0, 1)]
            mid = (-56 + 44 * math.cos(u), 44 * math.sin(u))
            return line(curve(lambda t: tuple((1-t)**2 * start[n] + 2*t*(1-t) * mid[n] + t*t * end[n] for n in (0, 1))), 1.8 if k else 1), .85, 0
        a.append(ray)
    add(a, lambda k: (seg((64, 0), (64 + (34 if k >= 3 else 1), 0), 6), 1 if k >= 3 else 0, 0))
    for r in (10, 19):
        add(a, lambda k, r=r: (circle(64, 0, r if k >= 3 else 2), 0, 1.6 if k >= 3 else 0))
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
    # an unseen glow passes straight through a thick wall and changes what is behind it
    far = [-34, -4, 26, 70, 92]
    a = [lambda k: (circle(-62, 0, 14 + k % 2 * 3), 1, 0)]
    for r in (22, 30):
        add(a, lambda k, r=r: (circle(-62, 0, r + k % 2 * 4), 0, 1.2))
    add(a, lambda k: (box(0, 0, 18, 136), .25, 1.6))
    for y in (-46, -23, 0, 23, 46):
        add(a, lambda k, y=y: (seg((-9, y), (9, y), .8), .8, 0))
    for y in (-44, -15, 15, 44):
        def ray(k, y=y):
            f = lambda t: (-40 + (far[k] + 40) * t, y * (.4 + .9 * t) + 5 * math.sin(t * 22 - k * 2))
            return line(curve(f, 70), 1.6), .9, 0
        a.append(ray)
    for i, (x, y) in enumerate(((48, -34), (66, 6), (46, 42))):           # round things come out warped
        def thing(k, x=x, y=y, i=i):
            warp = 0 if far[k] < x else .45
            return even([(x + 13 * (1 + warp * math.sin(3 * u + i)) * math.cos(u), y + 13 * (1 + warp * math.sin(5 * u)) * math.sin(u)) for u in (TAU * j / 30 for j in range(30))]), .7 if warp else .15, 1.4
        a.append(thing)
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
    # a still head, and a cup, a book and a key float round it
    lift = [0, 18, 46, 62, 56]
    a = [lambda k: (head(-4, 40, .9), .9, .3)]
    add(a, lambda k: (diamond(-4, 26, [2, 5, 8, 9, 9][k], 1.3), 1, 0))
    shapes = (((-12, -10), (12, -10), (10, 12), (-10, 12)),                                   # cup
              ((-17, -12), (0, -8), (17, -12), (17, 10), (0, 14), (-17, 10)),                 # book
              ((-18, -3), (4, -3), (6, -9), (16, -9), (18, 0), (16, 9), (6, 9), (4, 3), (-8, 3), (-8, 9), (-13, 9), (-13, 3), (-18, 3)))  # key
    for i, (x, pts) in enumerate(zip((-62, 6, 62), shapes)):
        def place(k, x=x, i=i):
            return x, 66 - lift[k] * (1.5, 2.2, 1.3)[i]
        def thing(k, pts=pts, i=i, place=place):
            x, y = place(k)
            u = lift[k] / 120 * (1 if i % 2 else -1)
            return even([(x + px * math.cos(u) - py * math.sin(u), y + px * math.sin(u) + py * math.cos(u)) for px, py in pts]), .45, 1.6
        a.append(thing)
        add(a, lambda k, place=place: (circle(*place(k), 24 if k else 2), 0, .7 if k else 0))
        add(a, lambda k, place=place: (seg((-4, 26), (place(k)[0], place(k)[1] + 14), .5), .35 if k else 0, 0))
    add(a, lambda k: (line([(-90, 80), (-40, 80)], 1.2), .6, 0))
    add(a, lambda k: (line([(34, 80), (90, 80)], 1.2), .6, 0))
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
