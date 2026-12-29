"""Morph cards for Body Enhancement, written to enhancement.html. Run with python3 -B."""
from engine import *

def arrow(x, y, u, size=1.0):
    """An arrow head and shaft, its tip at (x, y), pointing along angle u."""
    c, s = math.cos(u), math.sin(u)
    return even([(x + px * size * c - py * size * s, y + px * size * s + py * size * c)
                 for px, py in ((0, 0), (-13, -7), (-10, -1.5), (-34, -1.5), (-34, 1.5), (-10, 1.5), (-13, 7))])

def super_strength():
    # one small figure lifts a whole mountain
    lift = [0, 4, 30, 50, 48]
    a = []
    add(a, lambda k: (even([(-86, 26 - lift[k]), (-48, -10 - lift[k]), (-30, 0 - lift[k]), (2, -40 - lift[k]), (26, -10 - lift[k]), (46, -22 - lift[k]), (86, 26 - lift[k]),
                            (40, 34 - lift[k]), (0, 28 - lift[k]), (-42, 36 - lift[k])]), .45, 2))
    add(a, lambda k: (person(0, 62, 22), .95, 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (seg((side * 16, 66), (side * 24, 30 - lift[k]), 5), 1, 0))
    add(a, lambda k: (line([(-90, 86), (90, 86)], 2), .9, 0))
    for i, x in enumerate((-58, -36, 36, 58)):                        # the ground cracks
        add(a, lambda k, x=x: (line([(x, 87), (x + 6, 95), (x - 2, 104)], 1.2), .9 if k >= 2 else 0, 0))
    for i, x in enumerate((-60, -20, 30, 66)):                        # rocks shake loose
        add(a, lambda k, x=x, i=i: (poly(x, 36 - lift[k] + (k * 13 + i * 7) % 30, 4.5 if k >= 2 else .2, 5, i + k), .8, 0))
    return a

def super_speed():
    spot = [(-72, 46), (-18, -34), (22, 30), (70, -44), (-72, 46)]
    a = []
    add(a, lambda k: (diamond(*spot[k], 12, 1.3), 1, 0))
    for n in range(1, 4):                                    # after-images
        add(a, lambda k, n=n: (diamond(*[spot[k][i] + (spot[max(k - 1, 0)][i] - spot[k][i]) * n * .24 for i in (0, 1)], 12 - n * 2.4, 1.3), .55 - n * .13, .8))
    add(a, lambda k: (line(([spot[0]] + spot[:k + 1] + [spot[k]] * 4)[:5], 1.6), .8 if 0 < k < 4 else 0, 0))
    for i in range(22):                                      # rain that seems to hang still
        x, y = -90 + (i * 47) % 181, -88 + (i * 71) % 177
        add(a, lambda k, x=x, y=y: (seg((x, y + k * .8), (x - 2, y + 9 + k * .8), .9), .45, 0))
    return a

def invulnerability():
    a = []
    add(a, lambda k: (poly(0, 0, 30 + (2 if k == 2 else 0), 6, math.pi / 6), .3, 2))
    add(a, lambda k: (poly(0, 0, 17, 6, math.pi / 6), 1, 0))
    add(a, lambda k: (circle(0, 0, 44 if k == 2 else 38), 0, 1.4 if k == 2 else .6))
    reach = [96, 62, 34, 34, 34]
    for i in range(6):                                       # arrows fly in and break
        u = i * TAU / 6 + .25
        add(a, lambda k, u=u: (arrow(reach[k] * math.cos(u), reach[k] * math.sin(u), u + math.pi), .9 if k < 3 else 0, 0))
        for n, (off, size) in enumerate(((-.5, 5), (.1, 7), (.6, 4))):
            def bit(k, u=u, off=off, size=size, n=n):
                r = [36, 36, 36, 52 + n * 6, 68 + n * 9][k]
                v = u + off * [0, 0, .3, .7, 1][k]
                return poly(r * math.cos(v), r * math.sin(v), size, 3, k * 1.3 + n), .85 if k >= 3 else 0, 0
            a.append(bit)
    return a

def stamina():
    # four start together; three tire and stop, one never does
    a = []
    lanes = (-54, -18, 18, 54)
    where = ([0, 40, 68, 80, 84], [0, 36, 56, 62, 62], [0, 30, 40, 42, 42], [0, 44, 90, 134, 178])
    for n, (y, run) in enumerate(zip(lanes, (where[0], where[1], where[3], where[2]))):
        add(a, lambda k, y=y: (line([(-80, y + 13), (80, y + 13)], .8), .5, 0))
        x = lambda k, run=run: -70 + run[k] % 150
        tired = lambda k, n=n: 0 if n == 2 else max(0, k - 1) / 3
        add(a, lambda k, x=x, y=y, tired=tired, n=n: (circle(x(k), y + tired(k) * 5, 10, 10 - tired(k) * 5), 1 if n == 2 else .7 - tired(k) * .5, 1.2))
        for t in (1, 2, 3):
            add(a, lambda k, x=x, y=y, t=t, n=n: (seg((x(k) - 12 - t * 9, y - 6 + t * 4), (x(k) - 12 - t * 9 - 7, y - 6 + t * 4), 1.6), .9 if n == 2 and k else 0, 0))
    return a

def agility():
    posts = [(-70, 52), (-24, 20), (26, 48), (70, -6)]
    spot = [(-70, 36), (-48, -40), (-24, 4), (26, 32), (70, -22)]
    a = []
    for x, top in posts:
        add(a, lambda k, x=x, top=top: (box(x, (top + 84) / 2, 7, 84 - top), .35, 1))
        add(a, lambda k, x=x, top=top: (box(x, top, 20, 4), 1, 0))
    add(a, lambda k: (line([(-92, 84), (92, 84)], 1.4), .8, 0))
    add(a, lambda k: (diamond(*spot[k], 11, 1.5), 1, 0))
    for i in range(4):                                       # the arc of each leap
        (x0, y0), (x1, y1) = spot[i], spot[i + 1]
        add(a, lambda k, i=i, x0=x0, y0=y0, x1=x1, y1=y1:
            (line(curve(lambda t: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 40 * math.sin(math.pi * t))), 1), .7 if k > i else 0, 0))
    return a

def regeneration():
    gone = [0, 1.0, .65, .3, 0]
    a = [lambda k: (circle(0, 0, 14 + (3 if k == 4 else 0)), 1, 0)]
    for i in range(8):
        u = i * TAU / 8 - math.pi / 2
        lost = i in (0, 1, 5)
        def petal(k, u=u, lost=lost):
            size = 1 - (gone[k] if lost else 0)
            return lens(18 * math.cos(u), 18 * math.sin(u), u, 62 * size + 3, 17 * size + 1), .45, 1.2
        a.append(petal)
        if lost:                                             # the piece that was cut away drifts off
            def fallen(k, u=u):
                far = [18, 46, 62, 72, 80][k]
                return lens(far * math.cos(u), far * math.sin(u) + [0, 0, 12, 26, 40][k], u + k * .5, 40, 8), [0, .5, .3, .12, 0][k], .6
            a.append(fallen)
    add(a, lambda k: (circle(0, 0, 30 + k * 14), 0, .8 if k in (2, 3, 4) else 0))
    return a

def immortality():
    fill = [0, .25, .5, .75, 1.0]
    a = []
    add(a, lambda k: (even([(-34, -58), (34, -58), (4, 0), (34, 58), (-34, 58), (-4, 0)]), .07, 1.4))
    for y in (-63, 63):
        add(a, lambda k, y=y: (box(0, y, 84, 7), 1, 0))
    add(a, lambda k: (even([(-30 * (1 - fill[k]) - 2, -4 - 46 * (1 - fill[k])), (30 * (1 - fill[k]) + 2, -4 - 46 * (1 - fill[k])), (0, -2)]), .8, 0))
    add(a, lambda k: (even([(-32, 56), (32, 56), (0, 54 - 44 * fill[k] - 1)]), .8, 0))
    add(a, lambda k: (seg((0, 0), (0, 52), .8), .9 if k < 4 else 0, 0))
    for i in range(36):                                      # the years go round without end
        u = i * TAU / 36
        add(a, lambda k, u=u, i=i: (circle(90 * math.cos(u + k * .35), 90 * math.sin(u + k * .35), 1 + 3.4 * (i / 36)), .25 + .7 * (i / 36), 0))
    return a

def self_sustenance():
    # food, water and air drift past unneeded; the light within never dims
    a = [lambda k: (person(0, 16, 46), .12, 1.8)]
    add(a, lambda k: (circle(0, 28, 13 + k % 2 * 2), 1, 0))
    for i in range(8):
        u = i * TAU / 8
        add(a, lambda k, u=u: (seg((18 * math.cos(u), 28 + 18 * math.sin(u)), ((24 + k % 2 * 4) * math.cos(u), 28 + (24 + k % 2 * 4) * math.sin(u)), 1.6), 1, 0))
    drift = [0, 4, 10, 18, 26]
    things = (lambda x, y: even([(x, y - 14), (x + 11, y + 2), (x, y + 10), (x - 11, y + 2)]),          # water
              lambda x, y: circle(x, y, 12, 11),                                                        # food
              lambda x, y: line([(x - 14, y), (x - 6, y - 5), (x + 2, y), (x + 10, y - 5), (x + 16, y - 2)], 3))   # air
    for (x, y, side), make in zip(((-68, -40, -1), (66, -30, 1), (-66, 34, -1)), things):
        add(a, lambda k, x=x, y=y, side=side, make=make: (make(x + side * drift[k], y - drift[k] * .4), .55 - k * .08, 1.2))
        add(a, lambda k, x=x, y=y, side=side: (seg((x + side * drift[k] - 15, y - drift[k] * .4 - 15), (x + side * drift[k] + 15, y - drift[k] * .4 + 15), 2), .9 if k >= 1 else 0, 0))
    return a

def environmental_adaptation():
    a = [lambda k: (circle(0, 0, 34), .12, 1.8), lambda k: (diamond(0, 0, 14, 1.4), 1, 0)]
    for j, y in enumerate((-70, -46, 46, 70)):               # the surroundings turn to sea, then fire, then space
        def band(k, y=y, j=j):
            def f(t):
                x = -92 + 184 * t
                if k <= 1:
                    return x, y + 7 * math.sin(t * 4 * TAU + j + k)
                if k == 2:
                    return x, y - 15 * abs(math.sin(t * 9 * math.pi + j)) * (1 + .4 * math.sin(t * 7))
                return x, y + 1.5 * math.sin(t * TAU + j)
            return line(curve(f, 90), 1.4), .85 if k < 3 else .12, 0
        a.append(band)
    for i in range(14):
        x, y = -84 + (i * 53) % 169, -86 + (i * 67) % 173
        if math.hypot(x, y) < 48:
            x += 62 if x >= 0 else -62
        add(a, lambda k, x=x, y=y, i=i: (poly(x, y, [2, 4, 3, 6, 6][k] * (.6 + i % 3 * .3), 4 if k >= 3 else 12, 0), .9 if k else 0, 0))
    return a

def reactive_adaptation():
    a = [lambda k: (poly(0, 0, 26, 8, math.pi / 8), .3, 2), lambda k: (circle(0, 0, 9), 1, 0)]
    for i, u in enumerate((-math.pi / 2, .35, 2.6, math.pi - .2)):    # each blow grows its own armour
        def plate(k, u=u, i=i):
            on = k > i
            return sector(0, 0, 33 if on else 20, 47 if on else 21, u - .55, u + .55), .9 if on else 0, 0
        def thorn(k, u=u, i=i):
            on = k > i
            at = lambda r, w: (r * math.cos(w), r * math.sin(w))
            return even([at(46 if on else 20, u - .22), at(64 if on else 21, u), at(46 if on else 20, u + .22)]), 1 if on else 0, 0
        def shot(k, u=u, i=i):
            r = 52 if k == i else 96 if k < i else 70 + (k - i) * 9
            turn = u + (0 if k <= i else .3 * (k - i))
            return arrow(r * math.cos(turn), r * math.sin(turn), turn + math.pi), 1 if k == i else .25 if k > i else .7, 0
        a += [plate, thorn, shot]
    return a

def adhesion():
    spot = [(-44, 62, 0), (-58, 10, 0), (-58, -40, 0), (-20, -62, 1), (38, -62, 1)]
    a = []
    add(a, lambda k: (line([(-70, 86), (-70, -76), (74, -76)], 2.4), 1, 0))
    add(a, lambda k: (line([(-70, 86), (74, 86)], 1.4), .7, 0))
    for j in range(8):
        add(a, lambda k, j=j: (seg((-86, 78 - j * 22), (-72, 66 - j * 22), 1), .4, 0))
    def walker(k):
        x, y, ceiling = spot[k]
        return even([(x + 11 * math.cos(TAU * i / 30) * (1.5 if ceiling else 1), y + 11 * math.sin(TAU * i / 30) * (1 if ceiling else 1.5)) for i in range(30)]), 1, 0
    a.append(walker)
    for i, (x, y, ceiling) in enumerate(spot[:4]):           # sticky prints left behind
        def mark(k, x=x, y=y, ceiling=ceiling, i=i):
            px, py = (x, -72) if ceiling else (-66, y)
            r = 7 if k > i else .1
            return circle(px, py, r * (1.5 if ceiling else .5), r * (.5 if ceiling else 1.5)), .55 if k > i else 0, 0
        a.append(mark)
    for n in range(5):
        def thread(k, n=n):
            x, y, ceiling = spot[k]
            off = (n - 2) * 5
            start = (x + off, y - 8) if ceiling else (x - 8, y + off)
            end = (x + off * 1.6, -75) if ceiling else (-69, y + off * 1.8)
            return seg(start, end, .7), .7, 0
        a.append(thread)
    return a

def matter_eating():
    gap = [62, 40, 14, 40, 14]
    left = [1.0, 1.0, .62, .62, .2]
    a = []
    for side in (-1, 1):                                     # two rows of teeth
        add(a, lambda k, side=side: (box(0, side * (gap[k] + 30), 150, 12), .9, 0))
        for i in range(7):
            x = -60 + i * 20
            add(a, lambda k, x=x, side=side: (even([(x - 9, side * (gap[k] + 24)), (x + 9, side * (gap[k] + 24)), (x, side * (gap[k] + 2))]), .5, 1))
    add(a, lambda k: (box(0, 0, 44 * left[k], 34 * left[k]), 1, 0))
    add(a, lambda k: (box(0, 0, 62 * left[k], 48 * left[k]), .1, 1.2))
    for i in range(14):
        u = i * 2.4
        def crumb(k, u=u, i=i):
            r = [2, 4, 30 + i % 4 * 9, 46 + i % 4 * 10, 52 + i % 3 * 12][k]
            return poly(r * math.cos(u), r * math.sin(u) * .5, 2 + i % 3, 4, k + i), .9 if k > 1 else 0, 0
        a.append(crumb)
    return a

def conditional_empowerment():
    path_ = [(-78, 6), (-58, -48), (-28, -70), (0, -74), (0, -74)]
    size = [10, 13, 18, 30, 36]
    a = []
    add(a, lambda k: (circle(*path_[k], 17), .2, 1.4))       # a moon rises and fills
    add(a, lambda k: (circle(path_[k][0] + [20, 14, 7, 0, 0][k] * .3, path_[k][1], 17 * [.15, .4, .7, 1, 1][k]), 1, 0))
    add(a, lambda k: (poly(0, 30, size[k], 8, math.pi / 8), 1, 0))
    for i, r in enumerate((14, 24, 36)):
        add(a, lambda k, r=r, i=i: (poly(0, 30, size[k] + r * (k / 4), 8, math.pi / 8), 0, (1.6 - i * .4) if k > i else 0))
    for i in range(12):
        u = i * TAU / 12
        def flare(k, u=u, i=i):
            near = size[k] + 8
            far = near + [1, 3, 8, 26 if i % 2 else 18, 40 if i % 2 else 26][k]
            return seg((near * math.cos(u), 30 + near * math.sin(u)), (far * math.cos(u), 30 + far * math.sin(u)), 2), .9 if k else 0, 0
        a.append(flare)
    add(a, lambda k: (line([(-92, 92), (92, 92)], 1.4), .7, 0))
    return a

SCENES = {"Super strength": super_strength, "Super speed": super_speed, "Invulnerability": invulnerability, "Stamina": stamina,
          "Agility": agility, "Regeneration": regeneration, "Immortality": immortality, "Self-sustenance": self_sustenance,
          "Environmental adaptation": environmental_adaptation, "Reactive adaptation": reactive_adaptation, "Adhesion": adhesion,
          "Matter eating": matter_eating, "Conditional empowerment": conditional_empowerment}

build("Body Enhancement", "enhancement", COLORS[2], SCENES)
