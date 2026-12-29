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
    # the very same person stands in every place on the map at once
    a = []
    spots = ((0, 14), (-58, -46), (60, -50), (-62, 58), (58, 56))
    there = [1, 1, 3, 5, 5]
    for i, (x, y) in enumerate(spots):
        add(a, lambda k, x=x, y=y, i=i: (person(x, y, 20) if i < there[k] else circle(x, y, .2), .85 if i < there[k] else 0, 0))
        add(a, lambda k, x=x, y=y: (line([(x - 28, y + 22), (x + 28, y + 22)], 1.8), .9, 0))
    add(a, lambda k: (even([(-90, -24), (-74, -46), (-62, -24)]), .25, 1.2))        # mountain
    add(a, lambda k: (circle(86, -40, 11), .25, 1.2))                               # tree
    add(a, lambda k: (seg((86, -29), (86, -26), 2), 1, 0))
    add(a, lambda k: (even([(-40, 80), (-40, 66), (-30, 56), (-20, 66), (-20, 80)]), .25, 1.2))   # house
    add(a, lambda k: (line(curve(lambda t: (16 + 30 * t, 76 + 4 * math.sin(t * 4 * math.pi + k))), 1.4), .8, 0))   # sea
    for x, y in spots[1:]:
        add(a, lambda k, x=x, y=y: (line([(0, 14), (x * .5, y * .5 + 7), (x, y)], .6), .35 if 0 < k < 4 else 0, 0))
    return a

def time_control():
    # sand falls, hangs still in the air, then runs back up
    top = [44, 30, 30, 40, 50]
    a = [lambda k: (even([(-50, -78), (50, -78), (50, -70), (8, -4), (8, 4), (50, 70), (50, 78), (-50, 78), (-50, 70), (-8, 4), (-8, -4), (-50, -70)]), .05, 2.4)]
    add(a, lambda k: (even([(-top[k] * .62, -6 - top[k]), (top[k] * .62, -6 - top[k]), (4, -10), (-4, -10)]), .6, 0))
    pile = [20, 34, 34, 24, 14]
    add(a, lambda k: (even([(-44, 70), (0, 70 - pile[k]), (44, 70)]), .6, 0))
    y = [(0, 0), (1, 14), (1, 14), (1, 2), (1, -12)]
    for i in range(7):
        add(a, lambda k, i=i: (circle((i % 3 - 1) * 2.5, -4 + i * 6.5 + y[k][1] * .6, 3.4), 1, 0))
    for x in (-9, 9):
        add(a, lambda k, x=x: (box(70 + x, 0, 9, 34), 1 if k == 2 else 0, 0))
    def turn_arrow(k):
        x, d = -70, -1 if k >= 3 else 1
        return even([(x - 4, -26 * d), (x + 4, -26 * d), (x + 4, 10 * d), (x + 13, 10 * d), (x, 30 * d), (x - 13, 10 * d), (x - 4, 10 * d)]), 0 if k == 2 else .9, 0
    a.append(turn_arrow)
    return a

SCENES = {"Flight": flight, "Teleportation": teleportation, "Dimension travel": dimension_travel,
          "Pocket dimension": pocket_dimension, "Omnipresence": omnipresence, "Time control": time_control}

build("Travel, Space & Time", "travel", COLORS[7], SCENES)
