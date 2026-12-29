"""Morph cards for Travel, Space & Time, written to travel.html. Run with python3 -B."""
from engine import *

def flight():
    lift = [56, 26, -8, -36, -52]
    beat = [.5, -.35, .45, -.35, .1]
    a = [lambda k: (diamond(0, lift[k], 13, 1.6), 1, 0)]
    for side in (-1, 1):
        for n in range(5):                                   # wings beat as it climbs
            def feather(k, side=side, n=n):
                u = math.pi / 2 - side * (math.pi / 2 + beat[k] - n * .2)
                return lens(side * 9, lift[k] - 4, u, 72 - n * 10, 9 - n), .75 - n * .12, .9
            a.append(feather)
    for x, y in ((-62, 66), (30, 80), (64, 50)):             # clouds fall away below
        for dx, r in ((-14, 9), (0, 13), (14, 9)):
            add(a, lambda k, x=x, y=y, dx=dx, r=r: (circle(x + dx, y + k * 9, r), .09, .7))
    for x in (-18, 0, 18):
        add(a, lambda k, x=x: (seg((x, lift[k] + 26), (x, lift[k] + 26 + [1, 20, 30, 34, 26][k]), 1.2), .5 if k else 0, 0))
    return a

def teleportation():
    gone = [1.0, .45, 0, .45, 1.0]                           # here, nowhere, there
    at = [-52, -52, 0, 52, 52]
    a = []
    add(a, lambda k: (diamond(at[k], 0, max(.3, 26 * gone[k]), 1.5), .3, 1.6 * gone[k]))
    add(a, lambda k: (diamond(at[k], 0, max(.2, 12 * gone[k]), 1.5), 1, 0))
    for x in (-52, 52):
        add(a, lambda k, x=x: (circle(x, 56, 30, 8), .1, 1.4))
        add(a, lambda k, x=x: (circle(x, 56, 17, 4.5), 0, .8))
    for i in range(36):                                      # scattered into dust and gathered again
        u, far = i * 2.4, i % 4
        def mote(k, u=u, far=far, i=i):
            if k in (0, 4):
                return circle(at[k], 0, .1), 0, 0
            x = [0, -40, (i * 29) % 97 - 48, 40, 0][k]
            y = ((i * 17) % 61 - 30) * (1.7 if k == 2 else 1)
            return diamond(x + far * 4 * math.cos(u), y, 2 + i % 3, 1.3), .9, 0
        a.append(mote)
    return a

def dimension_travel():
    deep = [0, .25, .5, .75, 1.0]
    a = []
    for i in range(7):                                       # doorway after doorway, each turned further
        def frame(k, i=i):
            r = 92 * ((i + deep[k]) / 7) ** 1.4 + 4
            turn = math.pi / 4 + (i + deep[k]) * .28
            return poly(0, 0, r * 1.05, 4, turn), .05, .5 + i * .22
        a.append(frame)
    add(a, lambda k: (diamond(0, 0, [20, 15, 10, 6, 3][k], 1.4), 1, 0))      # the traveller going in
    for i in range(16):
        u = i * TAU / 16
        add(a, lambda k, u=u, i=i: (seg((30 * math.cos(u + k * .4), 30 * math.sin(u + k * .4)),
                                        ((30 + [6, 14, 26, 40, 56][k]) * math.cos(u + k * .4 + .2), (30 + [6, 14, 26, 40, 56][k]) * math.sin(u + k * .4 + .2)), .8), .5 if k else 0, 0))
    return a

def pocket_dimension():
    wide = [2, 22, 46, 52, 52]                               # a private room opens out of thin air
    inside = [0, 0, 1, 2, 3]
    a = []
    add(a, lambda k: (box(0, 0, wide[k] * 2, 132), .1, 1.8))
    add(a, lambda k: (box(0, 0, max(1, wide[k] * 2 - 14), 118), .08, .8))
    for side in (-1, 1):
        add(a, lambda k, side=side: (seg((side * wide[k], -66), (side * (wide[k] + 26 * (k > 0)), -82 + 4 * (k == 0)), 1), .7 if k else 0, 0))
        add(a, lambda k, side=side: (seg((side * wide[k], 66), (side * (wide[k] + 26 * (k > 0)), 82 - 4 * (k == 0)), 1), .7 if k else 0, 0))
    for y in (-18, 22):                                      # shelves, and things kept on them
        add(a, lambda k, y=y: (line([(-wide[k] + 8, y), (max(-wide[k] + 9, wide[k] - 8), y)], 2), .9 if k >= 2 else 0, 0))
    for n, (x, y, sides) in enumerate(((-24, -32, 3), (6, -32, 20), (28, -31, 4), (-20, 9, 6), (16, 9, 5), (0, 46, 4))):
        add(a, lambda k, x=x, y=y, sides=sides, n=n: (poly(x, y, 11 if inside[k] * 2 > n else .2, sides, -math.pi / 2), .5 + n % 3 * .25, .9 if inside[k] * 2 > n else 0))
    return a

def omnipresence():
    far = [0, .4, .75, 1.0, 1.08]
    spots = [(0, 0)] + [(36 * math.cos(u), 36 * math.sin(u)) for u in (i * TAU / 6 for i in range(6))] + \
            [(74 * math.cos(u), 74 * math.sin(u)) for u in (i * TAU / 12 + .26 for i in range(12))]
    a = []
    for i, (x, y) in enumerate(spots):                       # one, then everywhere at once
        r = 14 if i == 0 else 9 if i < 7 else 7
        add(a, lambda k, x=x, y=y, r=r: (diamond(x * min(1, far[k] * 1.4), y * min(1, far[k] * 1.4), r if k or (x, y) == (0, 0) else .2, 1.3), 1 if (x, y) == (0, 0) else .7, 0))
        add(a, lambda k, x=x, y=y, r=r: (circle(x * min(1, far[k] * 1.4), y * min(1, far[k] * 1.4), r * 1.6 if k >= 2 else .2), 0, .8 if k >= 2 else 0))
    for i in range(1, 7):
        add(a, lambda k, x=spots[i][0], y=spots[i][1]: (seg((0, 0), (x * far[k], y * far[k]), .6), .4 if k else 0, 0))
    add(a, lambda k: (circle(0, 0, 92), 0, .8 if k >= 3 else 0))
    return a

def time_control():
    hand = [-1.57, .5, .5, -.9, -1.57]                       # forward, stopped, then wound back
    a = [lambda k: (circle(0, 0, 74), .07, 1.8), lambda k: (circle(0, 0, 6), 1, 0)]
    for i in range(12):
        u = i * TAU / 12
        add(a, lambda k, u=u, i=i: (seg((62 * math.cos(u), 62 * math.sin(u)), ((70 if i % 3 else 72) * math.cos(u), (70 if i % 3 else 72) * math.sin(u)), 2.6 if i % 3 == 0 else 1.2), .9, 0))
    for lag, al in ((0, 1.0), (.3, .35), (.6, .15)):
        def minute(k, lag=lag, al=al):
            u = hand[k] - (lag if k in (1,) else -lag if k in (3,) else 0)
            return seg((0, 0), (56 * math.cos(u), 56 * math.sin(u)), 2.4), al if not lag or k in (1, 3) else 0, 0
        a.append(minute)
    add(a, lambda k: (seg((0, 0), (36 * math.cos(hand[k] * .4 - 1), 36 * math.sin(hand[k] * .4 - 1)), 3.6), 1, 0))
    for x in (-9, 9):                                        # the pause
        add(a, lambda k, x=x: (box(x, 30, 9, 26), 1 if k == 2 else 0, 0))
    for side in (-1, 1):
        def arrow_(k, side=side):
            u = [0, 1.0, 1.0, -1.0, 0][k]
            v = -math.pi / 2 + side * 1.5 + u
            at = lambda r, w: (r * math.cos(w), r * math.sin(w))
            d = .16 if k < 3 else -.16
            return even([at(79, v), at(93, v), at(86, v + d)]), 1 if k else 0, 0
        a.append(arrow_)
        add(a, lambda k, side=side: (sector(0, 0, 85, 87, -math.pi / 2 + side * 1.5 + [0, 1.0, 1.0, -1.0, 0][k] - .7, -math.pi / 2 + side * 1.5 + [0, 1.0, 1.0, -1.0, 0][k]), .6 if k else 0, 0))
    return a

SCENES = {"Flight": flight, "Teleportation": teleportation, "Dimension travel": dimension_travel,
          "Pocket dimension": pocket_dimension, "Omnipresence": omnipresence, "Time control": time_control}

build("Travel, Space & Time", "travel", COLORS[7], SCENES)
