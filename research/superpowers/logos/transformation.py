"""Morph cards for Body Transformation, written to transformation.html. Run with python3 -B."""
from engine import *

def star(x, y, r, inner, points, turn=-math.pi / 2):
    return even([(x + (r if i % 2 == 0 else inner) * math.cos(turn + i * math.pi / points),
                  y + (r if i % 2 == 0 else inner) * math.sin(turn + i * math.pi / points)) for i in range(points * 2)])

def shapeshifting():
    # you (left) study someone else (right) and turn into their twin
    def own(k, r):
        if k <= 1:
            return circle(-44, 0, r)
        if k == 2:
            return poly(-44, 0, r * 1.1, 5, -math.pi / 2)
        return star(-44, 0, r * 1.3, r * .6, 5)
    a = []
    for r, al, w in ((34, .15, 1.5), (20, .4, .8), (8, 1, 0)):
        add(a, lambda k, r=r, al=al, w=w: (own(k, r), al, w))
        add(a, lambda k, r=r, al=al, w=w: (star(44, 0, r * 1.3, r * .6, 5), al, w))
    for y in (-18, 0, 18):                                   # the study: lines reaching from them to you
        add(a, lambda k, y=y: (seg((-6, y), (6 if k == 0 else -2, y), 1), .8 if k in (1, 2) else 0, 0))
    add(a, lambda k: (seg(([44, 30, -30, -44, -44][k], -58), ([44, 30, -30, -44, -44][k], 58), 1.4), .8 if k in (1, 2, 3) else 0, 0))
    for i in range(12):
        u = i * TAU / 12
        add(a, lambda k, u=u: (circle(-44 + 56 * math.cos(u + k * .3), 56 * math.sin(u + k * .3), 2.4 if k in (2, 3) else .1), .7, 0))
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
    # a person comes apart in pieces that move on their own, then fit back
    out = [0, .45, 1.0, .7, 0]
    a = []
    pieces = (([(16 * math.cos(u), -58 + 16 * math.sin(u)) for u in (TAU * i / 24 for i in range(24))], 0, -28, .3),
              ([(-18, -38), (18, -38), (18, 14), (-18, 14)], 0, 0, 0),
              ([(-21, -36), (-33, -34), (-40, 14), (-30, 16)], -44, -6, -.8),
              ([(21, -36), (33, -34), (40, 14), (30, 16)], 44, -14, .9),
              ([(-18, 17), (-2, 17), (-6, 76), (-18, 76)], -30, 12, .5),
              ([(2, 17), (18, 17), (18, 76), (6, 76)], 30, 16, -.4))
    for i, (pts, dx, dy, turn) in enumerate(pieces):
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        def part(k, pts=pts, dx=dx, dy=dy, turn=turn, cx=cx, cy=cy):
            f = out[k]
            u = turn * f
            return even([(cx + (px - cx) * math.cos(u) - (py - cy) * math.sin(u) + dx * f, cy + (px - cx) * math.sin(u) + (py - cy) * math.cos(u) + dy * f) for px, py in pts]), .6, 1.4
        a.append(part)
        add(a, lambda k, cx=cx, cy=cy, dx=dx, dy=dy: (seg((cx, cy), (cx + dx * out[k], cy + dy * out[k]), .6), .4 if 0 < k < 4 else 0, 0))
    return a

def fusion():
    # two people walk together and become one larger being
    gap = [62, 38, 16, 0, 0]
    a = []
    for side, al in ((-1, .25), (1, .8)):
        add(a, lambda k, side=side, al=al: (person(side * gap[k], 22, 34) if k < 3 else person(0, 14, 56), al if k < 3 else .3, 1.6))
    add(a, lambda k: (box(0, 46, 2, 46) if k >= 3 else circle(0, 46, .2), 1 if k >= 3 else 0, 0))
    add(a, lambda k: (circle(-13, 34, 9 if k >= 3 else .2), 0, 2.4 if k >= 3 else 0))
    add(a, lambda k: (diamond(14, 34, 10 if k >= 3 else .2, 1.3), 1 if k >= 3 else 0, 0))
    for r in (74, 90):
        add(a, lambda k, r=r: (circle(0, 8, r if k >= 3 else 3), 0, 1 if k >= 3 else 0))
    for side in (-1, 1):
        for y in (0, 24, 48):
            add(a, lambda k, side=side, y=y: (seg((side * (gap[k] + 36), y), (side * (gap[k] + 54), y), 1.2), .7 if 0 < k < 3 else 0, 0))
    return a

def extra_body_parts():
    grow = [.08, .4, .75, 1.0, 1.0]
    a = [lambda k: (circle(0, 8, 22), .3, 1.8), lambda k: (circle(0, 8, 9), 1, 0)]
    arms = ((-1, (-62, -30)), (1, (62, -30)), (-1, (-58, 56)), (1, (58, 56)))
    for n, (side, (tx, ty)) in enumerate(arms):              # new arms unfold, each ending in a hand
        def tip(k, side=side, tx=tx, ty=ty, n=n):
            g = grow[max(0, k - n // 2)]
            return tx * g, 8 + (ty - 8) * g + 5 * math.sin(k + n)
        def limb(k, side=side, tip=tip):
            x, y = tip(k)
            return line(curve(lambda t: (side * 18 + (x - side * 18) * t + side * 14 * math.sin(math.pi * t), 8 + (y - 8) * t)), 4), 1, 0
        a.append(limb)
        add(a, lambda k, tip=tip: (circle(*tip(k), 8), .5, 1.2))
        for f in (-.6, 0, .6):
            def finger(k, f=f, side=side, tip=tip, n=n):
                x, y = tip(k)
                u = math.atan2(y - 8, x - side * 18) + f
                return seg((x + 7 * math.cos(u), y + 7 * math.sin(u)), (x + 19 * math.cos(u), y + 19 * math.sin(u)), 2.6), 1 if grow[k] > .3 else 0, 0
            a.append(finger)
    for i, (x, y, size) in enumerate(((0, -34, 20), (-32, -66, 13), (32, -66, 13), (0, 68, 14))):   # eyes open one by one
        def eye(k, x=x, y=y, size=size, i=i):
            return lens(x - size, y, 0, size * 2, size * .55 * (1 if k > i else .06)), .15, 1.3
        a.append(eye)
        add(a, lambda k, x=x, y=y, size=size, i=i: (circle(x, y, size * .32 if k > i else .1), 1, 0))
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
          "Extra body parts": extra_body_parts, "Symbiotic bonding": symbiotic_bonding}

build("Body Transformation", "transformation", COLORS[3], SCENES)
