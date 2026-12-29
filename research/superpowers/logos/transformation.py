"""Morph cards for Body Transformation, written to transformation.html. Run with python3 -B."""
from engine import *

def star(x, y, r, inner, points, turn=-math.pi / 2):
    return even([(x + (r if i % 2 == 0 else inner) * math.cos(turn + i * math.pi / points),
                  y + (r if i % 2 == 0 else inner) * math.sin(turn + i * math.pi / points)) for i in range(points * 2)])

def shapeshifting():
    def form(k, r):
        if k == 0:
            return circle(0, 0, r)
        if k == 1:
            return poly(0, 0, r * 1.15, 3, -math.pi / 2)
        if k == 2:
            return poly(0, 0, r * 1.1, 4, math.pi / 4)
        if k == 3:
            return star(0, 0, r * 1.3, r * .55, 5)
        return even([(r * 1.3 * math.cos(t) * abs(math.sin(2 * t)) ** .3, r * 1.3 * math.sin(t) * abs(math.sin(2 * t)) ** .3) for t in (TAU * (i + .5) / 60 for i in range(60))])
    a = []
    for r, al, w in ((66, .12, 1.4), (48, .25, 1), (30, .5, .8), (14, 1, 0)):
        add(a, lambda k, r=r, al=al, w=w: (form(k, r), al, w))
    for i in range(16):
        u = i * TAU / 16
        add(a, lambda k, u=u, i=i: (circle(88 * math.cos(u + k * .3), 88 * math.sin(u + k * .3), 1.6 + (i + k) % 4 * .7), .7, 0))
    return a

def elasticity():
    half = [26, 60, 90, 16, 44]
    a = []
    def spring(k):
        pts = [(-half[k] + 2 * half[k] * t, math.sin(t * 9 * TAU) * (38 - half[k] * .3)) for t in (i / 140 for i in range(141))]
        return line(pts, 2.4), 1, 0
    a.append(spring)
    for side in (-1, 1):
        add(a, lambda k, side=side: (circle(side * half[k], 0, 8), 1, 0))
        add(a, lambda k, side=side: (circle(side * half[k], 0, 15), 0, 1))
    for y in (-56, 56):                                      # the stretch, measured
        add(a, lambda k, y=y: (line([(-half[k], y), (half[k], y)], .9), .5, 0))
        for side in (-1, 1):
            add(a, lambda k, y=y, side=side: (seg((side * half[k], y - 6), (side * half[k], y + 6), 1.2), .7, 0))
    return a

def size_change():
    size = [14, 36, 68, 8, 22]
    a = []
    add(a, lambda k: (diamond(0, 80 - size[k] * 1.25, size[k], 1.25), .3, 1.8))
    add(a, lambda k: (diamond(0, 80 - size[k] * 1.25, size[k] * .45, 1.25), 1, 0))
    add(a, lambda k: (line([(-92, 80), (92, 80)], 1.6), .9, 0))
    for x, w, h in ((-72, 26, 30), (-44, 18, 44), (48, 22, 36), (74, 26, 24)):   # a town that stays the same size
        add(a, lambda k, x=x, w=w, h=h: (box(x, 80 - h / 2, w, h), .2, .9))
        add(a, lambda k, x=x, w=w, h=h: (even([(x - w / 2 - 3, 80 - h), (x, 80 - h - w * .55), (x + w / 2 + 3, 80 - h)]), .6, 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (line(curve(lambda t: (side * (size[k] + 9), 80 - size[k] * 2.5 * t)), .8), .5 if k else 0, 0))
    return a

def body_substance_change():
    # one body: flesh, then faceted stone, then water, then flame
    def body(k, r):
        if k <= 1:
            return poly(0, 0, r, 40 if k == 0 else 7, -math.pi / 2)
        if k == 2:
            return blot(0, 0, r, 4, .14)
        if k == 3:
            return flame(0, r, r * 1.6, r * 2.4, r * .2)
        return poly(0, 0, r, 6, -math.pi / 2)
    a = []
    add(a, lambda k: (body(k, 62), .2, 1.8))
    add(a, lambda k: (body(k, 42), .4, 0))
    add(a, lambda k: (body(k, 22), 1, 0))
    for i in range(7):
        u = i * TAU / 7
        add(a, lambda k, u=u: (seg((0, 0), (60 * math.cos(u), 60 * math.sin(u)), 1), .7 if k in (1, 4) else 0, 0))
    for i in range(14):
        u = i * 2.4
        def bit(k, u=u, i=i):
            r = 74 + i % 3 * 8
            x, y = r * math.cos(u), r * math.sin(u)
            if k == 3:
                return diamond(x * .7, -34 - (i * 13) % 56, 3, 1.8), .9, 0
            if k == 2:
                return circle(x, y, 2 + i % 3 * 1.4), 0, 1
            return poly(x, y, 3 + i % 3, 4 if k == 1 else 6, k + i), .7 if k else 0, 0
        a.append(bit)
    return a

def density_control():
    y = [0, -46, -64, 48, 40]
    fill = [.35, .06, .03, 1.0, 1.0]
    r = [32, 36, 40, 26, 26]
    a = []
    add(a, lambda k: (circle(0, y[k], r[k]), fill[k], 1.6))
    for f in (.68, .36):
        add(a, lambda k, f=f: (circle(0, y[k], r[k] * f), 0, .5 + 2 * fill[k]))
    floor = [0, 0, 0, 15, 11]
    add(a, lambda k: (line(curve(lambda t: (-90 + 180 * t, 76 + floor[k] * math.exp(-((t - .5) * 7) ** 2))), 2), 1, 0))
    for i, x in enumerate((-46, -30, -14, 14, 30, 46)):
        add(a, lambda k, x=x, i=i: (line([(x * .6, 82), (x, 90 + i % 3 * 3), (x * 1.1, 98)], 1), .9 if k >= 3 else 0, 0))
    for i in range(10):                                      # light enough to drift
        x = -52 + i * 11.6
        add(a, lambda k, x=x, i=i: (circle(x + 5 * math.sin(k + i), 40 - (i * 29) % 80 - k * 8, 2 + i % 3), .7 if k in (1, 2) else 0, .8 if k in (1, 2) else 0))
    return a

def intangibility():
    at = [-78, -38, 0, 40, 78]
    a = []
    for row in range(8):                                     # a solid wall
        for col in range(3):
            x, y = -16 + col * 16 + (row % 2) * 8 - 4, -70 + row * 20
            add(a, lambda k, x=x, y=y: (box(x, y, 13, 16), .2, .9))
    add(a, lambda k: (circle(at[k], 0, 22), .15 if k == 2 else .35, 1.4))
    add(a, lambda k: (diamond(at[k], 0, 11, 1.3), .45 if k == 2 else 1, 0))
    for n in (1, 2, 3):
        add(a, lambda k, n=n: (circle(at[max(k - n, 0)], 0, 22 - n * 4), 0, 1 - n * .25 if k else 0))
    for r in (30, 40):
        add(a, lambda k, r=r: (circle(0, 0, r if k == 2 else 2), 0, .6 if k == 2 else 0))
    add(a, lambda k: (line([(-92, 80), (92, 80)], 1.6), .9, 0))
    return a

def invisibility():
    seen = [1.0, .5, .12, 0, .5]
    a = []
    for y in range(-70, 71, 20):                             # what is behind shows through
        add(a, lambda k, y=y: (line(curve(lambda t: (-88 + 176 * t, y + 3 * math.sin(t * 2 * TAU + y))), 1), .45, 0))
    add(a, lambda k: (diamond(0, 0, 44, 1.45), seen[k] * .35, 2 * seen[k]))
    add(a, lambda k: (diamond(0, 0, 24, 1.45), seen[k], 0))
    for i in range(32):                                      # only a shimmer of its edge is left
        t = i / 8
        corners = [(0, -68), (47, 0), (0, 68), (-47, 0)]
        (x0, y0), (x1, y1) = corners[int(t) % 4], corners[(int(t) + 1) % 4]
        x, y = x0 + (x1 - x0) * (t % 1), y0 + (y1 - y0) * (t % 1)
        add(a, lambda k, x=x, y=y, i=i: (circle(x, y, [.1, 1.2, 2.2, 1.6, 1.2][k] * (1 if (i + k) % 3 else 1.8)), .9 if k else 0, 0))
    return a

def duplication():
    places = [[(0, 0)], [(-34, 0), (34, 0)], [(-34, -34), (34, -34), (-34, 34), (34, 34)],
              [(-56, -34), (0, -34), (56, -34), (-56, 34), (0, 34), (56, 34)]]
    places.append(places[-1])
    a = []
    for i in range(6):
        def copy_(k, i=i, part=0):
            x, y = places[k][i % len(places[k])]
            return x, y
        add(a, lambda k, i=i, copy_=copy_: (diamond(*copy_(k), 22, 1.3), .25, 1.4))
        add(a, lambda k, i=i, copy_=copy_: (diamond(*copy_(k), 9, 1.3), 1, 0))
    for r, al in ((76, .9), (90, .5)):
        add(a, lambda k, r=r, al=al: (circle(0, 0, r + (k % 2) * 3), 0, al))
    return a

def body_splitting():
    out = [0, 20, 36, 16, 0]
    turn = [0, .2, .9, 1.4, TAU / 6]
    a = []
    add(a, lambda k: (circle(0, 0, 9), 1, 0))
    for i in range(6):
        u = i * TAU / 6
        def piece(k, u=u, i=i):
            v = u + turn[k]
            mid = v + TAU / 12
            dx, dy = out[k] * math.cos(mid), out[k] * math.sin(mid)
            a_ = [v + .04 + (TAU / 6 - .08) * j / 14 for j in range(15)]
            return even([(dx + 50 * math.cos(t), dy + 50 * math.sin(t)) for t in a_] + [(dx + 17 * math.cos(t), dy + 17 * math.sin(t)) for t in reversed(a_)]), .85 if i % 2 else .4, 1
        a.append(piece)
    for r in (26, 92):
        add(a, lambda k, r=r: (circle(0, 0, r), 0, .6 if 0 < k < 4 else 0))
    return a

def fusion():
    gap = [62, 38, 16, 0, 0]
    a = []
    add(a, lambda k: (circle(-gap[k], 0, 36 if k < 4 else 44), .3, 1.6))
    add(a, lambda k: (poly(gap[k], 0, 44, 3, -math.pi / 2 + (0 if k < 4 else math.pi)), .3, 1.6))
    add(a, lambda k: (star(0, 0, 54 if k >= 3 else 2, 27 if k >= 3 else 1, 6), .85 if k >= 3 else 0, 0))
    add(a, lambda k: (circle(0, 0, 12 if k >= 3 else .1), 1, 0))
    for r in (64, 80):
        add(a, lambda k, r=r: (circle(0, 0, r if k >= 3 else 3), 0, (1.2 if r == 64 else .6) if k >= 3 else 0))
    for side in (-1, 1):
        for y in (-20, 0, 20):
            add(a, lambda k, side=side, y=y: (seg((side * (gap[k] + 40), y), (side * (gap[k] + 58), y), 1), .6 if k < 3 else 0, 0))
    return a

def hair_control():
    a = [lambda k: (dome(0, -48, 30, 30), .9, 0), lambda k: (circle(0, -86, 6), 1, 0)]
    reach = [0, .25, .65, 1.0, 1.0]
    for i in range(11):                                      # strands that reach and take hold
        s = (i - 5) / 5
        def strand(k, s=s, i=i):
            goal = (34 * math.cos(math.pi / 2 + s * 2.2), 52 - 20 * math.sin(math.pi / 2 + s * 2.2)) if abs(s) < .7 else (s * 86, 66)
            start = (s * 27, -48)
            end = (s * 46 + (goal[0] - s * 46) * reach[k], 52 + (goal[1] - 52) * reach[k])
            f = lambda t: (start[0] + (end[0] - start[0]) * t + math.sin(math.pi * t) * (s * 34 + 9 * math.sin(t * 6 + k + i)),
                           start[1] + (end[1] - start[1]) * t)
            return line(curve(f, 60), 1.6 if i % 2 else 2.6), 1 if i % 2 == 0 else .6, 0
        a.append(strand)
    add(a, lambda k: (poly(0, 48, 17, 6, k * .25), .35, 1.6))
    add(a, lambda k: (diamond(0, 48, 7, 1.3), 1, 0))
    return a

def symbiotic_bonding():
    wound = [.1, .5, .9, 1.2, 1.35]
    a = [lambda k: (circle(0, 0, 13), 1, 0), lambda k: (circle(0, 0, 22 + (k % 2) * 3), 0, 1)]
    for arm, al in ((0, 1.0), (math.pi, .5)):                # two lives winding round each other
        def body(k, arm=arm, al=al):
            def side(edge):
                pts = []
                for i in range(61):
                    t = i / 60
                    u, r = arm + t * TAU * wound[k], 30 + 58 * t
                    w = edge * 13 * math.sin(math.pi * t) ** .7
                    pts.append(((r + w) * math.cos(u), (r + w) * math.sin(u)))
                return pts
            return even(side(1) + side(-1)[::-1][1:-1]), al, .8
        a.append(body)
        for n in range(5):
            def mote(k, arm=arm, n=n):
                t = .15 + n * .18
                u, r = arm + t * TAU * wound[k], 30 + 58 * t
                return circle((r + 22) * math.cos(u), (r + 22) * math.sin(u), 3.5 - n * .4), .7 if k else 0, 0
            a.append(mote)
    return a

SCENES = {"Shapeshifting": shapeshifting, "Elasticity": elasticity, "Size change": size_change,
          "Body substance change": body_substance_change, "Density control": density_control, "Intangibility": intangibility,
          "Invisibility": invisibility, "Duplication": duplication, "Body splitting": body_splitting, "Fusion": fusion,
          "Hair control": hair_control, "Symbiotic bonding": symbiotic_bonding}

build("Body Transformation", "transformation", COLORS[3], SCENES)
