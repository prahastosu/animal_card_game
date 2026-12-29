"""Morph cards for Mind, written to mind.html. Run with python3 -B."""
from engine import *

exec(MORPH[MORPH.index("def telepathy"):MORPH.index("CARDS = [")])   # the approved card, unchanged

FACE = [(-20, 66), (-19, 44), (-32, 30), (-40, 10), (-41, -10), (-33, -30), (-16, -42), (6, -44), (24, -36),
        (35, -20), (37, -6), (46, 11), (37, 15), (38, 22), (34, 26), (36, 32), (30, 44), (14, 44), (13, 66)]

def head(x, y, size=1.0, side=1, w=.8):
    """The same fine profile as on the Telepathy card, facing right when side is 1."""
    ends = [FACE[0]] + FACE + [FACE[-1]]
    smooth = [tuple(.5 * (2*b[n] + (c[n]-a[n])*t + (2*a[n]-5*b[n]+4*c[n]-d[n])*t*t + (3*b[n]-a[n]-3*c[n]+d[n])*t**3) for n in (0, 1))
              for a, b, c, d in zip(ends, ends[1:], ends[2:], ends[3:]) for t in (i / 6 for i in range(6))] + [FACE[-1]]
    pts = [(x + side * size * px, y + size * py) for px, py in smooth]
    return even(pts + [(px, py + w) for px, py in reversed(pts)])

def heart(x, y, r):
    return even([(x + r / 16 * 16 * math.sin(t) ** 3, y - r / 16 * (13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)))
                 for t in (TAU * i / 60 for i in range(60))])

def mind_control():
    a = [lambda k: (head(0, 30, .8), .8, .3)]
    bar = [0, -12, 10, -8, 0]                                # the strings are pulled, the mind follows
    add(a, lambda k: (seg((-50, -82 + bar[k]), (50, -82 - bar[k]), 4), 1, 0))
    for x, ex, ey in ((-46, -24, 8), (-18, -8, 2), (18, 10, 4), (46, 24, 14)):
        add(a, lambda k, x=x, ex=ex, ey=ey: (seg((x, -82 + bar[k] * -x / 50), (ex + bar[k] * .6, ey), .7), .9, 0))
        add(a, lambda k, ex=ex, ey=ey: (circle(ex + bar[k] * .6, ey, 3.5), 1, 0))
    for r, al in ((17, 1.6), (10, 1.2), (4, 1)):
        add(a, lambda k, r=r, al=al: (poly(bar[k] * .6, 14, r, 30 if k == 0 else 4, k * .7), 0, al))
    return a

def memory_change():
    swap = [0, .2, .5, .85, 1.0]                             # one memory is pulled out and another slid in
    a = []
    for i, x in enumerate((-64, -32, 0, 32, 64)):
        if i != 2:
            add(a, lambda k, x=x: (box(x, 0, 26, 38), .15, 1.2))
            add(a, lambda k, x=x, i=i: (poly(x, 0, 8, 3 + i, -math.pi / 2), .9, 0))
    add(a, lambda k: (box(0, -74 * swap[k], 26, 38), .15 * (1 - swap[k]), 1.2 * (1 - swap[k] * .7)))
    add(a, lambda k: (circle(0, -74 * swap[k], 8), 1 - swap[k], 0))
    add(a, lambda k: (box(0, 74 * (1 - swap[k]), 26, 38), .5 * swap[k], 1.2))
    add(a, lambda k: (diamond(0, 74 * (1 - swap[k]), 9, 1.3), swap[k], 0))
    add(a, lambda k: (line([(-86, 26), (86, 26)], 1), .7, 0))
    add(a, lambda k: (line([(-86, -26), (86, -26)], 1), .7, 0))
    for i in range(14):
        x = -78 + i * 12
        for y in (-32, 32):
            add(a, lambda k, x=x, y=y: (box(x - (k * 4) % 12, y, 4, 4), .6, 0))
    return a

def emotion_control():
    size = [20, 34, 24, 40, 30]                              # calm, then stirred, then soothed again
    wild = [1, 7, 2, 13, 1]
    a = []
    add(a, lambda k: (heart(0, -4, size[k]), 1, 0))
    for n, al in ((1.6, .28), (2.3, .12)):
        add(a, lambda k, n=n, al=al: (heart(0, -4, size[k] * n), al, 1))
    for j, y in enumerate((-74, 56, 74)):
        add(a, lambda k, y=y, j=j: (line(curve(lambda t: (-90 + 180 * t, y + wild[k] * math.sin(t * 7 * math.pi + j + k) * math.sin(math.pi * t)), 90), 1.4), .9 - j * .2, 0))
    for side in (-1, 1):
        for i, y in enumerate((-30, -6, 18)):
            add(a, lambda k, side=side, y=y, i=i: (seg((side * (size[k] * 2.3 + 8), y), (side * (size[k] * 2.3 + 14 + wild[k]), y - (1 - i) * wild[k] * .6), 1.2), .7 if k in (1, 3) else 0, 0))
    return a

def illusion():
    shift = [0, 16, 34, 46, 46]                              # one thing seems to be many
    a = []
    add(a, lambda k: (poly(0, -6, 30, 3, -math.pi / 2), .9, 0))
    for side in (-1, 1):
        for n, al in ((1, .4), (1.75, .18)):
            add(a, lambda k, side=side, n=n, al=al: (poly(side * shift[k] * n, -6 + 5 * math.sin(k * 2 + n), 30, 3 if k < 3 else 4 if side < 0 else 30, -math.pi / 2), al if k else 0, 1.1 if k else 0))
    for y in (40, 52, 64, 76):                               # and the ground itself wavers
        add(a, lambda k, y=y: (line(curve(lambda t: (-90 + 180 * t, y + k * 1.6 * math.sin(t * 5 * math.pi + y * .3 + k * 1.7)), 70), 1), .75 - (y - 40) * .012, 0))
    for r in (58, 74):
        add(a, lambda k, r=r: (circle(0, -6, r + 6 * math.sin(k + r), r - 6 * math.sin(k + r)), 0, .6 if k else .1))
    return a

def dream_control():
    a = [lambda k: (head(-34, 46, .72), .8, .3)]
    drift = [0, 1, 2, 3, 4]
    for x, y, r in ((-20, -2, 5), (-6, -20, 8)):
        add(a, lambda k, x=x, y=y, r=r: (circle(x, y, r if k else .2), 0, 1.2 if k else 0))
    for dx, dy, r in ((0, 0, 30), (-26, 8, 20), (27, 6, 22), (6, -18, 20)):
        add(a, lambda k, dx=dx, dy=dy, r=r: (circle(26 + dx * min(1, k / 2), -52 + dy * min(1, k / 2), r * min(1, .1 + k / 2)), .09, .8 if k else 0))
    def moon(k):                                             # inside, the dreamer shapes what appears
        if k < 3:
            out = [(16 * math.cos(u), 16 * math.sin(u)) for u in (math.pi / 2 + math.pi * i / 24 for i in range(25))]
            back = [(8 * math.cos(u), 16 * math.sin(u)) for u in (math.pi * 3 / 2 - math.pi * i / 24 for i in range(25))]
            return even([(26 + x, -52 + y) for x, y in out + back[1:-1]]), 1 if k else 0, 0
        return heart(26, -52, 15) if k == 3 else flame(26, -38, 22, 34), 1, 0
    a.append(moon)
    for i, (x, y) in enumerate(((-10, -68), (58, -74), (66, -40), (4, -36), (44, -26))):
        add(a, lambda k, x=x, y=y, i=i: (diamond(x, y, (4 + (i + k) % 3 * 2) if k else .1, 1.3), .9, 0))
    return a

def sleep():
    open_ = [20, 14, 7, 1, 1]                                # the eye grows heavy and shuts
    a = []
    lid = lambda h: [(x, 6 - h * (1 - (x / 56) ** 2)) for x in range(-56, 57, 7)]
    add(a, lambda k: (even(lid(open_[k]) + [(x, 12 - y) for x, y in reversed(lid(open_[k]))][1:-1]), .1, 1.6))
    add(a, lambda k: (circle(0, 6, min(14, open_[k] * .75)), 1 if open_[k] > 2 else 0, 0))
    add(a, lambda k: (line([(x, 6 + max(3, open_[k]) * (1 - (x / 56) ** 2)) for x in range(-56, 57, 7)], 2.4), 1, 0))
    for x in (-36, -18, 0, 18, 36):
        add(a, lambda k, x=x: (seg((x, 9 + max(3, open_[k]) * (1 - (x / 56) ** 2)), (x * 1.22, 22 + max(3, open_[k]) * (1 - (x / 56) ** 2)), 1.2), .9 if k >= 2 else 0, 0))
    for n, (x, y, s) in enumerate(((22, -34, 8), (40, -56, 11), (62, -80, 15))):
        add(a, lambda k, x=x, y=y, s=s, n=n: (line([(x - s, y - s), (x + s, y - s), (x - s, y + s), (x + s, y + s)], 2.4), 1 if k > n + 1 else 0, 0))
    for i in range(12):
        x = -86 + (i * 41) % 90
        add(a, lambda k, x=x, i=i: (circle(x, -84 + (i * 29) % 60, 1 + i % 3 if k >= 3 else .1), .7, 0))
    for y in (62, 76):
        add(a, lambda k, y=y: (line(curve(lambda t: (-84 + 168 * t, y + (7 - k * 1.4) * math.sin(t * 5 * math.pi + k + y)), 70), 1), .5, 0))
    return a

def mind_breaking():
    crack = [0, 0, 4, 18, 34]                                # the shell holds, cracks, then comes apart
    a = []
    for i in range(10):
        u0, u1 = i * TAU / 10, (i + 1) * TAU / 10
        mid = (u0 + u1) / 2
        def shard(k, u0=u0, u1=u1, mid=mid, i=i):
            d = crack[k] * (1 + (i % 3) * .4)
            tw = (i % 2 * 2 - 1) * crack[k] / 120
            at = lambda r, u: (d * math.cos(mid) + r * math.cos(u + tw), d * math.sin(mid) + r * math.sin(u + tw))
            return even([at(24, u0), at(58, u0), at(62, mid), at(54, u1), at(24, u1), at(30, mid)]), .35 if i % 2 else .65, .9
        a.append(shard)
    add(a, lambda k: (circle(0, 0, [16, 16, 14, 9, 5][k]), 1, 0))
    for i in range(6):
        u = i * TAU / 6 + .5
        def bolt(k, u=u):
            pts = [(r * math.cos(u + w), r * math.sin(u + w)) for r, w in ((8, 0), (28, .2), (44, -.14), (66, .12), (88, -.05))]
            pts = pts if k >= 2 else [pts[0]] * 5
            return line(pts, 1.6), 1 if k >= 2 else 0, 0
        a.append(bolt)
    return a

def personality_change():
    turn = [0, 0, .35, .75, 1.0]                             # the same head, a different person inside
    a = [lambda k: (head(0, 12, 1.45), .85, .3)]
    for i, r in enumerate((30, 20, 10)):
        def core(k, i=i, r=r):
            sides = 30 if turn[k] < .3 else 3 if turn[k] > .7 else 4
            return poly(-2, -12, r, sides, -math.pi / 2 + turn[k] * math.pi), .25 + i * .3, 1.2
        a.append(core)
    for i in range(12):
        u = i * TAU / 12
        add(a, lambda k, u=u, i=i: (circle(-2 + 40 * math.cos(u + turn[k] * 3), -12 + 40 * math.sin(u + turn[k] * 3), 2.6 if 0 < turn[k] < 1 else 1), .8, 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (sector(0, -8, 78, 81, -math.pi / 2 + side * .5 - .4 + turn[k], -math.pi / 2 + side * .5 + .4 + turn[k]), .6, 0))
    return a

def intellect_change():
    level = [1, 2, 4, 6, 6]                                  # thought lights up branch by branch
    a = [lambda k: (head(0, 22, 1.3), .8, .3)]
    nodes = [(-2, 18), (-18, -2), (14, -4), (-28, -26), (-6, -30), (22, -28), (6, -48)]
    for i, (p, q) in enumerate(((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (4, 6))):
        add(a, lambda k, p=p, q=q, i=i: (seg(nodes[p], nodes[q], .9), 1 if i < level[k] else .12, 0))
    for i, (x, y) in enumerate(nodes):
        add(a, lambda k, x=x, y=y, i=i: (circle(x, y, 6 if i <= level[k] else 3), 1 if i <= level[k] else .25, 0))
    for i in range(9):
        u = math.pi + (i + .5) * math.pi / 9
        add(a, lambda k, u=u: (seg((64 * math.cos(u), -20 + 64 * math.sin(u)), ((64 + [1, 4, 12, 24, 28][k]) * math.cos(u), -20 + (64 + [1, 4, 12, 24, 28][k]) * math.sin(u)), 1.6), .9 if k > 1 else 0, 0))
    return a

def imperceptibility():
    fade = [1.0, .65, .3, .08, 0]                            # they stop noticing: the gaze slides past
    a = [lambda k: (head(0, 8, .9), fade[k] * .9, .3 * fade[k])]
    for side in (-1, 1):
        for y in (-44, 44):
            look = [0, .2, .5, .8, 1.0]
            def eye(k, side=side, y=y):
                return lens(side * 72 - 14, y, 0, 28, 9), .12, 1.2
            a.append(eye)
            add(a, lambda k, side=side, y=y, look=look: (circle(side * 72 + side * look[k] * 6, y - math.copysign(look[k] * 3, -y), 4), 1, 0))
            add(a, lambda k, side=side, y=y: (seg((side * 54, y * .82), (side * 30, y * .4), .7), fade[k] * .8, 0))
    for i in range(30):
        u = i * 2.4
        add(a, lambda k, u=u, i=i: (circle(34 * math.cos(u) * (1 + k * .12), 8 + 44 * math.sin(u) * (1 + k * .12), 1.4 if 0 < k < 4 else .1), .7 * (1 - fade[k] * .5), 0))
    return a

SCENES = {"Telepathy": telepathy, "Mind control": mind_control, "Memory change": memory_change, "Emotion control": emotion_control,
          "Illusion": illusion, "Dream control": dream_control, "Sleep": sleep, "Mind breaking": mind_breaking,
          "Personality change": personality_change, "Intellect change": intellect_change, "Imperceptibility": imperceptibility}

build("Mind", "mind", COLORS[5], SCENES)
