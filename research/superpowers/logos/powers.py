"""Morph cards for Powers over Powers, written to powers.html. Run with python3 -B.

One convention across the page: a ring is a person, the four-point star inside it is their power.
"""
from engine import *

def spark(x, y, r):
    """The mark that stands for a power."""
    return even([(x + (r if i % 2 == 0 else r * .34) * math.cos(i * math.pi / 4 - math.pi / 2),
                  y + (r if i % 2 == 0 else r * .34) * math.sin(i * math.pi / 4 - math.pi / 2)) for i in range(8)])

def holder(a, x, y, r, al=.08):
    add(a, lambda k: (circle(x, y, r), al, 1.6))

def power_copying():
    a = []
    holder(a, -46, 0, 34)
    holder(a, 46, 0, 34)
    add(a, lambda k: (spark(-46, 0, 26), 1, 0))              # the original stays
    made = [0, .25, .55, 1.0, 1.0]
    add(a, lambda k: (spark(46, 0, 26), made[k], 1.4))
    for i in range(6):                                       # a light copy crosses over, traced line by line
        y = -20 + i * 8
        add(a, lambda k, y=y, i=i: (seg((-20, y), (-20 + 40 * min(1, k / 2), y), .8), .7 if k in (1, 2) else 0, 0))
    add(a, lambda k: (spark([-46, -18, 16, 46, 46][k], [0, -44, -44, 0, 0][k], 14), .45 if 0 < k < 3 else 0, 0))
    return a

def power_theft():
    a = []
    holder(a, -48, 14, 34)
    holder(a, 48, 14, 34)
    x = [-48, -38, -4, 40, 48]
    y = [14, -18, -38, -4, 14]
    add(a, lambda k: (spark(x[k], y[k], 24), 1, 0))          # it leaves one and lodges in the other
    add(a, lambda k: (spark(-48, 14, 24), 0, 1 if k >= 2 else 0))
    for n in (-10, 0, 10):                                   # claws of a grip
        add(a, lambda k, n=n: (line(curve(lambda t: (48 + (x[k] - 48) * t, 14 + (y[k] - 14) * t + n * math.sin(math.pi * t))), 1.1), .8 if k in (1, 2, 3) else 0, 0))
    add(a, lambda k: (circle(48, 14, 42 if k == 4 else 34), 0, 1 if k >= 3 else 0))
    return a

def power_nullification():
    spots = [(-58, -46), (58, -46), (-58, 46), (58, 46)]
    reach = [2, 30, 56, 98, 98]                              # a silence spreads and every power goes dark
    a = [lambda k: (circle(0, 0, 14), 1, 0)]
    for x, y in spots:
        out = lambda k, x=x, y=y: reach[k] >= math.hypot(x, y) - 20
        holder(a, x, y, 22)
        add(a, lambda k, x=x, y=y, out=out: (spark(x, y, 9 if out(k) else 18), 0 if out(k) else 1, 1 if out(k) else 0))
        add(a, lambda k, x=x, y=y, out=out: (seg((x - 20, y + 20), (x + 20, y - 20), 2.6), 1 if out(k) else 0, 0))
    for f, w in ((1.0, 1.8), (.7, 1)):
        add(a, lambda k, f=f, w=w: (poly(0, 0, max(3, reach[k] * f), 40, 0), .05, w if k else 0))
    return a

def power_granting():
    a = [lambda k: (circle(0, 0, 24), .1, 1.6), lambda k: (spark(0, 0, 20), 1, 0)]
    for i in range(5):                                       # one gives, others wake
        u = -math.pi / 2 + i * TAU / 5
        x, y = 68 * math.cos(u), 68 * math.sin(u)
        holder(a, x, y, 18, .06)
        add(a, lambda k, x=x, y=y, i=i: (spark(x, y, 14) if k > i % 3 + 1 else circle(x, y, 2), 1 if k > i % 3 + 1 else .3, 0))
        add(a, lambda k, x=x, y=y, i=i: (spark(x * min(1, max(0, k - i % 3) / 2), y * min(1, max(0, k - i % 3) / 2), 7), .8 if 0 < k - i % 3 < 2 else 0, 0))
        add(a, lambda k, x=x, y=y, i=i: (seg((x * .36, y * .36), (x * .72, y * .72), .7), .6 if k > i % 3 + 1 else 0, 0))
    return a

def power_scaling():
    size = [24, 40, 54, 9, 24]                               # turned up, then turned right down
    a = []
    holder(a, -16, 0, 58)
    add(a, lambda k: (spark(-16, 0, size[k]), 1, 0))
    for n in (8, 16):
        add(a, lambda k, n=n: (spark(-16, 0, size[k] + n), 0, .7 if k == 2 else 0))
    add(a, lambda k: (line([(66, -60), (66, 60)], 1.4), .8, 0))
    for i in range(9):
        add(a, lambda k, i=i: (seg((60, 56 - i * 14), (72, 56 - i * 14), 1), .5, 0))
    add(a, lambda k: (diamond(66, 56 - size[k] * 2.1, 11, .8), 1, 0))
    for d, sign in ((-72, -1), (72, 1)):
        add(a, lambda k, d=d, sign=sign: (even([(56, d), (66, d + sign * 10), (76, d)]), 1 if (k == 2 and sign < 0) or (k == 3 and sign > 0) else .25, 0))
    return a

def energy_absorption():
    fill = [8, 14, 22, 30, 38]                               # every blow feeds the centre
    a = [lambda k: (circle(0, 0, 40), .05, 2), lambda k: (circle(0, 0, fill[k]), 1, 0)]
    for i in range(8):
        u = i * TAU / 8 + .2
        def bolt(k, u=u, i=i):
            near = [72, 58, 46, 42, 40][k]
            far = near + [22, 30, 26, 14, 1][k]
            at = lambda r, w: (r * math.cos(u) - w * math.sin(u), r * math.sin(u) + w * math.cos(u))
            return even([at(near, 0), at((near + far) / 2, 6), at((near + far) / 2 - 4, 1), at(far, 3), at((near + far) / 2, -5), at((near + far) / 2 + 3, -1)]), .9 if k < 4 else 0, 0
        a.append(bolt)
    for r, al in ((52, .9), (66, .6), (82, .35)):
        add(a, lambda k, r=r, al=al: (circle(0, 0, r - (k % 3) * 4), 0, al))
    return a

def reflection():
    path_ = [(-72, -62), (-30, -26), (8, 4), (-28, 36), (-70, 66)]
    a = [lambda k: (box(22, 2, 9, 132), .25, 1.6)]
    for i in range(7):
        add(a, lambda k, i=i: (seg((27, -60 + i * 20), (40, -72 + i * 20), 1), .6, 0))
    def shot(k):
        x, y = path_[k]
        u = math.atan2(62, 72) if k < 2 else 0 if k == 2 else math.atan2(62, -72)
        c, s = math.cos(u), math.sin(u)
        return even([(x + px * c - py * s, y + px * s + py * c) for px, py in ((18, 0), (0, -10), (4, -2), (-24, -2), (-24, 2), (4, 2), (0, 10))]), 1, 0
    a.append(shot)
    add(a, lambda k: (line(curve(lambda t: (-72 + 88 * t, -62 + 74 * t)), .8), .5 if k else 0, 0))
    add(a, lambda k: (line(curve(lambda t: (16 - 86 * t, 12 + 74 * t)), .8), .5 if k >= 3 else 0, 0))
    for r in (10, 19, 28):
        add(a, lambda k, r=r: (sector(17, 8, r if k == 2 else 2, r + 2 if k == 2 else 3, math.pi * .65, math.pi * 1.35), 1 if k == 2 else 0, 0))
    return a

SCENES = {"Power copying": power_copying, "Power theft": power_theft, "Power nullification": power_nullification,
          "Power granting": power_granting, "Power scaling": power_scaling, "Energy absorption": energy_absorption,
          "Reflection": reflection}

build("Powers over Powers", "powers", COLORS[10], SCENES)
