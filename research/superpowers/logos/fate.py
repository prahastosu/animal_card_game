"""Morph cards for Fate & Rules, written to fate.html. Run with python3 -B."""
from engine import *

def turned(x, y, deg, pts):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return even([(x + px * c - py * s, y + px * s + py * c) for px, py in pts])

def luck_and_fate():
    spin = [0, 150, 300, 405, 405]                           # the wheel stops exactly where you want it
    a = [lambda k: (circle(0, 8, 70), .05, 2)]
    for i in range(8):
        def slice_(k, i=i):
            u = math.radians(i * 45 + spin[k] - 22.5 - 135)
            return sector(0, 8, 14, 64, u, u + math.radians(45)), .75 if i == 0 else .28 if i % 2 else .1, .7
        a.append(slice_)
    add(a, lambda k: (circle(0, 8, 10), 1, 0))
    add(a, lambda k: (even([(-10, -80), (10, -80), (0, -58)]), 1, 0))
    for x, y in ((-70, -62), (72, -54), (-78, 60), (76, 66)):
        add(a, lambda k, x=x, y=y: (diamond(x, y, 9 if k >= 3 else .2, 1.6), 1, 0))
    return a

def causality():
    # the last domino falls first: effect comes before cause
    lean = [[0] * 5, [0, 0, 0, 0, 62], [0, 0, 0, 55, 80], [0, 45, 62, 68, 82], [58, 62, 66, 72, 84]]
    a = [lambda k: (line([(-92, 44), (92, 44)], 2), 1, 0)]
    for i in range(5):
        def domino(k, i=i):
            x = -68 + i * 32
            return turned(x + 6, 44, lean[k][i], [(-12, -58), (0, -58), (0, 0), (-12, 0)]), .3 + i * .1, 1.2
        a.append(domino)
    add(a, lambda k: (sector(0, -26, 54, 56.5, math.pi + .5, TAU - .5), .8 if k else 0, 0))
    add(a, lambda k: (turned(-48, -52, 0, [(-12, 0), (3, -9), (3, 9)]), 1 if k else 0, 0))
    add(a, lambda k: (circle([92, 92, 70, 20, -80][k], -2, 6), 1 if k >= 2 else 0, 0))
    return a

def contracts():
    sign = [0, .5, 1.0, 1.0, 1.0]                            # both sign, the seal drops, the bond closes
    a = [lambda k: (box(0, -6, 116, 144), .07, 1.6)]
    for n, wide in enumerate((84, 70, 88, 56)):
        add(a, lambda k, n=n, wide=wide: (box(-44 + wide / 2, -60 + n * 16, wide, 4), .5, 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (line([(side * 46, 46), (side * 8, 46)], 1), .7, 0))
        add(a, lambda k, side=side: (line(curve(lambda t: (side * (44 - 34 * t * sign[k]), 38 - 7 * math.sin(t * sign[k] * 17) * (1 - t * .5))), 1.6), 1 if k else 0, 0))
    y = [-100, -100, -40, 24, 24]
    add(a, lambda k: (star_seal(0, y[k], 20), .9 if k >= 2 else 0, 0))
    add(a, lambda k: (circle(0, y[k], 9), .0, 1.4 if k >= 2 else 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (circle(side * (14 if k == 4 else 44), 76, 17, 11), 0, 3 if k >= 3 else 0))
    return a

def star_seal(x, y, r):
    return even([(x + (r if i % 2 == 0 else r * .82) * math.cos(i * math.pi / 14), y + (r if i % 2 == 0 else r * .82) * math.sin(i * math.pi / 14)) for i in range(28)])

def word_power():
    made = [0, .2, .55, 1.0, 1.0]                            # written lines lift off the page and become the thing
    key_parts = ((-46, -20, 0), (-6, -20, 40), (24, -20, 20), (38, -9, 10), (24, -5, 8))
    a = [lambda k: (box(0, 56, 124, 66), .05, 1.2)]
    for n, (tx, ty, wide) in enumerate(key_parts):
        x0, y0, w0 = -10 + (n % 2) * 18 - 8, 34 + n * 11, 78 - n * 9
        def stroke(k, n=n, tx=tx, ty=ty, wide=wide, x0=x0, y0=y0, w0=w0):
            f = made[k]
            goal_w, goal_h, gx, gy = [(34, 34, -36, -36), (52, 8, 4, -36), (8, 22, 26, -25), (8, 16, 12, -28), (.5, .5, -36, -36)][n]
            return box(x0 + (gx - x0) * f, y0 + (gy - y0) * f, w0 + (goal_w - w0) * f, 5 + (goal_h - 5) * f), .9, 0
        a.append(stroke)
    add(a, lambda k: (circle(-36, -36, 8 if k >= 3 else .2), 0, 1.6 if k >= 3 else 0))
    for i in range(12):
        u = i * TAU / 12
        add(a, lambda k, u=u: (seg((48 * math.cos(u), -36 + 34 * math.sin(u)), ((48 + (16 if k == 3 else 24)) * math.cos(u), -36 + (34 + (14 if k == 3 else 20)) * math.sin(u)), 1.2), .9 if k >= 3 else 0, 0))
    return a

def rule_imposition():
    wall = [.05, .55, 1.0, 1.0, 1.0]                         # inside your line, rain falls upwards
    a = [lambda k: (box(0, 14, 108 * wall[k], 116 * wall[k]), .08, 2.6), lambda k: (box(0, 14, 92 * wall[k], 100 * wall[k]), 0, .8)]
    for x in (-74, 74):
        for n in range(4):
            add(a, lambda k, x=x, n=n: (seg((x + n % 2 * 12 - 6, -76 + (n * 44 + k * 15) % 164), (x + n % 2 * 12 - 6, -62 + (n * 44 + k * 15) % 164), 1.6), .6, 0))
    for i, x in enumerate((-32, -10, 14, 34)):
        def drop(k, x=x, i=i):
            y = 56 - ((k * 22 + i * 27) % 84)
            return even([(x, y - 9), (x + 4.5, y + 1), (x, y + 5), (x - 4.5, y + 1)]), 1 if k >= 2 else 0, 0
        a.append(drop)
    add(a, lambda k: (even([(-18, -66), (-20, -86), (-9, -76), (0, -90), (9, -76), (20, -86), (18, -66)]), 1 if k >= 1 else .2, 0))
    return a

def linking():
    hit = [0, 0, 9, -7, 4]                                   # strike one and all of them jolt
    spots = [(-56, 40), (0, -52), (56, 40)]
    a = []
    for i, (x, y) in enumerate(spots):
        add(a, lambda k, x=x, y=y: (circle(x + hit[k], y, 20), .15, 1.8))
        add(a, lambda k, x=x, y=y: (diamond(x + hit[k], y, 9, 1.3), 1, 0))
        nx, ny = spots[(i + 1) % 3]
        add(a, lambda k, x=x, y=y, nx=nx, ny=ny: (line(curve(lambda t: (x + (nx - x) * t + hit[k] + 3 * hit[k] * math.sin(math.pi * t), y + (ny - y) * t)), 1.2), .9 if k else .25, 0))
        add(a, lambda k, x=x, y=y: (circle(x + hit[k], y, 29), 0, 1 if k >= 2 else 0))
    add(a, lambda k: (turned([-96, -84, -76, -84, -96][k], 40, 0, [(8, 0), (-10, -8), (-10, 8)]), 1 if 0 < k < 3 else 0, 0))
    return a

def intangible_trade():
    swap = [0, .2, .5, .85, 1.0]                             # a voice for a talent: things no hand could hold
    a = []
    for x in (-52, 52):
        add(a, lambda k, x=x: (bowl(x, 30, 34, 24), .12, 1.6))
        add(a, lambda k, x=x: (line([(x - 38, 30), (x + 38, 30)], 1.8), .9, 0))
    pos = lambda k, side: (side * 52 * (1 - 2 * swap[k]), 4 + side * 44 * math.sin(math.pi * swap[k]))
    for f in (-12, 0, 12):                                   # a voice: three waves
        add(a, lambda k, f=f: (line(curve(lambda t: (pos(k, -1)[0] - 18 + 36 * t, pos(k, -1)[1] + f * .7 + 5 * math.sin(t * TAU * 1.5 + k))), 1.6), .9, 0))
    add(a, lambda k: (poly(*pos(k, 1), 17, 5, -math.pi / 2), .35, 1.4))       # a talent: a small gem
    add(a, lambda k: (poly(*pos(k, 1), 7, 5, math.pi / 2), 1, 0))
    for d in (-1, 1):
        add(a, lambda k, d=d: (sector(0, 4, 68, 70, d * math.pi / 2 - .5, d * math.pi / 2 + .5), .6 if 0 < k < 4 else 0, 0))
        add(a, lambda k, d=d: (turned(d * -33, 4 + d * 61, 0 if d < 0 else 180, [(9 * -d, 0), (-3 * -d, -7), (-3 * -d, 7)]), .8 if 0 < k < 4 else 0, 0))
    return a

def inversion():
    flip = [1.0, .5, .03, -.5, -1.0]                         # top becomes bottom, full becomes empty
    a = []
    for dy, sides, al in ((-44, 3, 1.0), (44, 20, .12)):
        def body(k, dy=dy, sides=sides, al=al):
            f = flip[k]
            fill = al if f > 0 else 1.12 - al
            return poly(0, dy * f, 30, sides, -math.pi / 2 + (math.pi if f < 0 and sides == 3 else 0)), fill, 1.6
        a.append(body)
    add(a, lambda k: (line([(-70, 0), (70, 0)], 1.6), .9, 0))
    add(a, lambda k: (box(0, 0, 8, 8, 45), 1, 0))
    for side in (-1, 1):
        def arrow_(k, side=side):
            x, d = side * 66, side * flip[k]
            return even([(x - 3, -34 * d), (x + 3, -34 * d), (x + 3, 20 * d), (x + 11, 20 * d), (x, 38 * d), (x - 11, 20 * d), (x - 3, 20 * d)]), .7, 0
        a.append(arrow_)
    return a

def quantity_change():
    count = [1, 2, 4, 9, 3]                                  # more, many, then fewer
    cells = [(0, 0), (1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1), (1, -1), (-1, 1)]
    a = []
    for i, (cx, cy) in enumerate(cells):
        here = lambda k, i=i: i < count[k]
        add(a, lambda k, cx=cx, cy=cy, here=here: (poly(cx * 44 if here(k) else 0, cy * 44 - 10 if here(k) else -10, 17 if here(k) else .2, 6, math.pi / 6), .3, 1.4 if here(k) else 0))
        add(a, lambda k, cx=cx, cy=cy, here=here: (circle(cx * 44 if here(k) else 0, cy * 44 - 10 if here(k) else -10, 6 if here(k) else .2), 1, 0))
    for i in range(9):
        add(a, lambda k, i=i: (box(-64 + i * 16, 80, 9, 9), 1 if i < count[k] else .15, 0))
    return a

def severing():
    cut = [0, 0, 0, 14, 30]                                  # one clean stroke through a bond
    a = []
    for side in (-1, 1):
        add(a, lambda k, side=side: (circle(side * (62 + cut[k] * .4), 0, 22), .15, 1.8))
        add(a, lambda k, side=side: (diamond(side * (62 + cut[k] * .4), 0, 9, 1.3), 1, 0))
        for n, y in enumerate((-9, 0, 9)):
            def strand(k, side=side, y=y, n=n):
                f = lambda t: (side * (40 - 40 * t + cut[k] * t), y * math.cos(t * math.pi * 2.5) + cut[k] * t * t * (n - .4) * 1.6)
                return line(curve(f, 40), 2), .9, 0
            a.append(strand)
    x = [-70, -40, 0, 34, 60]
    y = [-92, -62, 0, 54, 88]
    add(a, lambda k: (even([(x[k] - 30, y[k] - 34), (x[k] + 6, y[k] + 2), (x[k], y[k] + 8), (x[k] - 34, y[k] - 30)]), 1 if 0 < k < 4 else 0, 0))
    add(a, lambda k: (line([(-44, -64), (44, 64)], .8), .9 if k >= 2 else 0, 0))
    return a

def opening_and_locking():
    open_ = [0, 0, .5, 1.0, 0]                               # the lock lifts, the door swings, and shuts again
    a = []
    add(a, lambda k: (box(36, -4, 70, 130), .06, 2))
    add(a, lambda k: (even([(1 + 0, -69), (71 - 46 * open_[k], -69 + 16 * open_[k]), (71 - 46 * open_[k], 61 - 16 * open_[k]), (1, 61)]), .35, 1.4))
    add(a, lambda k: (circle(60 - 44 * open_[k], -4, 4), 1, 0))
    add(a, lambda k: (box(-50, 26, 56, 44), .85, 0))
    lift = lambda k: [0, 16, 18, 18, 0][k]
    add(a, lambda k: (line(curve(lambda t: (-50 - 17 * math.cos(math.pi * t), 2 - lift(k) - 24 * math.sin(math.pi * t))), 6), 1, 0))
    add(a, lambda k: (seg((-67, 2 - lift(k)), (-67, 6 - lift(k) * (k == 0)), 6), 1, 0))
    add(a, lambda k: (seg((-33, 2 - lift(k)), (-33, 6), 6), 1, 0))
    add(a, lambda k: (circle(-50, 22, 6), 0, 2.4))
    add(a, lambda k: (line([(-92, 61), (92, 61)], 1.6), .9, 0))
    return a

def fourth_wall_awareness():
    out = [0, 0, .5, 1.0, 1.0]                               # a figure in a picture notices the frame, and you
    a = [lambda k: (box(0, 4, 128, 128), .04, 2.6), lambda k: (box(0, 4, 114, 114), 0, .7)]
    y = lambda k: 26 + 50 * out[k]
    add(a, lambda k: (circle(0, y(k) - 26 - 10 * out[k], 14 + 4 * out[k]), .3, 1.8))
    add(a, lambda k: (dome(0, y(k) + 14, 22 + 6 * out[k], 24), .8, 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (circle(side * (5 + out[k]) + (0 if k else 3), y(k) - 26 - 10 * out[k], 2.6 if k else 1.6), 1, 0))
        add(a, lambda k, side=side: (seg((side * 16, y(k) + 2), (side * (34 + 14 * out[k]), 68 if k >= 3 else y(k) + 16), 3), 1, 0))
    for x, h in ((-40, 34), (40, 26)):
        add(a, lambda k, x=x, h=h: (even([(x - 18, 62), (x, 62 - h), (x + 18, 62)]), .2, .8))
    add(a, lambda k: (circle(34, -34, 10), .2, 1))
    return a

SCENES = {"Luck and fate": luck_and_fate, "Causality": causality, "Contracts": contracts, "Word power": word_power,
          "Rule imposition": rule_imposition, "Linking": linking, "Intangible trade": intangible_trade, "Inversion": inversion,
          "Quantity change": quantity_change, "Severing": severing, "Opening and locking": opening_and_locking,
          "Fourth-wall awareness": fourth_wall_awareness}

build("Fate & Rules", "fate", COLORS[11], SCENES)
