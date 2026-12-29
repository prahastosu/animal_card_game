"""Morph cards for Soul & Spirit, written to soul.html. Run with python3 -B."""
from engine import *

def soul(x, y, size, sway=0.0):
    """A soul is always drawn the same way: a small flame."""
    return flame(x, y + size, size * 1.1, size * 2.4, sway)

def vessel(x, y, s=1.0):
    """An empty body: a tall capsule."""
    top = [(x + 22 * s * math.cos(math.pi + math.pi * i / 20), y - 24 * s + 22 * s * math.sin(math.pi + math.pi * i / 20)) for i in range(21)]
    low = [(x + 22 * s * math.cos(math.pi * i / 20), y + 24 * s + 22 * s * math.sin(math.pi * i / 20)) for i in range(21)]
    return even(top + low)

def soul_control():
    pulled = [0, .35, .7, 1.0, .5]                           # drawn out of the body, held, and put back
    a = [lambda k: (vessel(-38, 30, 1.1), .1, 1.6)]
    add(a, lambda k: (soul(-38 + 76 * pulled[k], 26 - 68 * pulled[k], 15, 6 * math.sin(k * 2)), 1, 0))
    add(a, lambda k: (line(curve(lambda t: (-38 + 76 * pulled[k] * t, 26 - 68 * pulled[k] * t - 14 * math.sin(math.pi * t) * pulled[k])), 1), .6 if k else 0, 0))
    for i, r in enumerate((24, 32)):
        add(a, lambda k, r=r: (sector(-38 + 76 * pulled[k], 26 - 68 * pulled[k], r, r + 2, -.6 + k, 3.2 + k), .8 if 0 < k else 0, 0))
    for n in range(3):
        add(a, lambda k, n=n: (seg((66, 14 + n * 20), (30 + pulled[k] * 4, -34 + n * 4), 1.4), .5 if k in (1, 2, 3) else 0, 0))
    add(a, lambda k: (circle(66, 40, 8), .8, 0))
    return a

def necromancy():
    up = [0, .12, .45, .85, 1.0]                             # what lay buried rises and obeys
    a = [lambda k: (line([(-92, 44), (92, 44)], 2), 1, 0)]
    for n, x in enumerate((-56, 0, 56)):
        h = lambda k, n=n: up[max(0, k - (n != 1))]
        add(a, lambda k, x=x, h=h: (even([(x - 13, 44), (x - 9, 44 - 46 * h(k)), (x + 9, 44 - 46 * h(k)), (x + 13, 44)]), .25, 1.2))
        add(a, lambda k, x=x, h=h: (circle(x, 44 - 60 * h(k), 13 * min(1, h(k) * 1.6) + .2), .5, 1.2))
        for side in (-1, 1):
            add(a, lambda k, x=x, h=h, side=side: (circle(x + side * 5, 44 - 60 * h(k), 2.4 if h(k) > .7 else .2), 1, 0))
            add(a, lambda k, x=x, h=h, side=side: (seg((x + side * 9, 44 - 38 * h(k)), (x + side * 24, 44 - 38 * h(k) - 26 * h(k) * (h(k) > .6)), 2.4), 1 if h(k) > .3 else 0, 0))
    for i in range(12):
        x = -80 + i * 14.5
        add(a, lambda k, x=x, i=i: (lens(x, 50 + (i % 3) * 9, i * 1.7, 9, 2.6), .6, 0))
    add(a, lambda k: (circle(0, -74, 12), .15, 1.2))
    return a

def mediumship():
    near = [0, .35, .7, 1.0, 1.0]                            # a candle, and someone on the other side answers
    a = [lambda k: (line([(-92, 4), (-30, 4), (30, 4), (92, 4)], 1), .5, 0)]
    add(a, lambda k: (box(0, -12, 12, 30), .4, 1.2))
    add(a, lambda k: (flame(0, -28, 12, 26, [0, 4, -5, 6, -3][k]), 1, 0))
    for al, y in ((1.0, -50), (.45, 58)):                    # above the line the living, below it the departed
        add(a, lambda k, al=al, y=y: (soul(-62, y, 13 * (1 if y < 0 else max(.1, near[k])), 4 * math.sin(k + y)), al if y < 0 else al * near[k], 0 if y < 0 else 1))
    add(a, lambda k: (dome(-62, -4, 17, 20), .7, 0))
    add(a, lambda k: (dome(56, 46 - 20 * near[k], 20, 24 * max(.1, near[k])), .2 * near[k], 1.2 * near[k]))
    add(a, lambda k: (circle(56, 14 - 6 * near[k], 13 * max(.02, near[k])), .2 * near[k], 1.2 * near[k]))
    for n in range(3):
        add(a, lambda k, n=n: (line(curve(lambda t: (36 - 76 * t, 30 + n * 14 - 46 * t + 6 * math.sin(t * 9 - k * 2 + n))), .9), .7 - n * .2 if k >= 3 else 0, 0))
    return a

def astral_projection():
    out = [0, .3, .65, 1.0, 1.0]                             # the spirit leaves, still tied by a thread
    a = [lambda k: (line([(-86, 66), (20, 66)], 2), .9, 0)]
    def lying(k, lift=0, lean=0, al=.3, w=1.4):
        parts = [(circle(-64, 50 - lift, 11), al, w), (even([(-48, 46 - lift), (-20, 40 - lift), (8, 48 - lift), (10, 60 - lift), (-48, 60 - lift)]), al, w)]
        return parts
    for n in range(2):
        add(a, lambda k, n=n: lying(k)[n])
        add(a, lambda k, n=n: lying(k, 86 * out[k], 0, .1 if k else 0, .9)[n])
    add(a, lambda k: (line(curve(lambda t: (-24 + 14 * math.sin(t * 5 + k) * t, 46 - (86 * out[k]) * t)), 1), .9 if k else 0, 0))
    for i in range(18):
        x, y = -86 + (i * 67) % 173, -88 + (i * 29) % 74
        add(a, lambda k, x=x, y=y, i=i: (diamond(x, y, 2.6 if (i + k) % 3 == 0 and k >= 2 else 1.2 if k >= 2 else .2, 1.8), .9, 0))
    add(a, lambda k: (circle(62, -44, 16), .12, 1.2))
    add(a, lambda k: (circle(55, -48, 13), 0, 1))
    return a

def possession():
    enter = [0, .4, .8, 1.0, 1.0]                            # one spirit slips into another body and takes over
    a = [lambda k: (vessel(34, 8, 1.35), .5 if k >= 3 else .08, 1.8)]
    add(a, lambda k: (soul(-66 + 100 * enter[k], 6 - 20 * math.sin(math.pi * enter[k]), 17 - 4 * enter[k], -7 * (k < 3)), 1, 0))
    add(a, lambda k: (soul(34 + 34 * enter[k], 6 + 54 * enter[k], 12 * (1 - enter[k] * .6)), .45 * (1 - enter[k] * .5), .8))
    for side in (-1, 1):
        add(a, lambda k, side=side: (circle(34 + side * 11, -34, 4 if k >= 3 else 1.4), 1, 0))
        add(a, lambda k, side=side: (seg((34 + side * 30, -4), (34 + side * [34, 34, 36, 64, 58][k], [30, 30, 24, -26, 12][k]), 3), 1 if k >= 3 else .35, 0))
    for n in (1, 2, 3):
        add(a, lambda k, n=n: (circle(-66 + 100 * enter[max(0, k - n)], 6 - 20 * math.sin(math.pi * enter[max(0, k - n)]), 6 - n), .5 - n * .1 if 0 < k < 4 else 0, 0))
    return a

def reincarnation():
    turn = [0, 1, 2, 3, 4]                                   # one soul, a new body each time round, keeping its stars
    a = [lambda k: (circle(0, 0, 62), 0, .9)]
    for i in range(4):
        u = -math.pi / 2 + i * TAU / 4
        add(a, lambda k, u=u, i=i: (vessel(62 * math.cos(u), 62 * math.sin(u), .42 + i * .07), .55 if turn[k] % 4 == i else .08, 1.3))
    add(a, lambda k: (soul(0, 0, 14 + k * 1.5, 5 * math.sin(k * 2)), 1, 0))
    for i in range(4):
        u = -math.pi / 2 + i * TAU / 4 + math.pi / 4
        def arrow_(k, u=u):
            at = lambda r, v: (r * math.cos(v), r * math.sin(v))
            return even([at(55, u - .06), at(62, u + .14), at(69, u - .06)]), .9, 0
        a.append(arrow_)
    for n in range(5):                                       # what is carried over
        v = -math.pi / 2 + (n - 2) * .42
        add(a, lambda k, v=v, n=n: (diamond(32 * math.cos(v), 32 * math.sin(v) + 2, 4.5 if n <= turn[k] else .2, 1.4), 1, 0))
    return a

def summoning():
    come = [0, 0, .3, .75, 1.0]                              # a drawn circle, and something answers it
    a = [lambda k: (circle(0, 50, 80, 28), .07, 1.8), lambda k: (circle(0, 50, 62, 21), 0, 1)]
    star_ = [(62 * math.cos(-math.pi / 2 + i * 4 * math.pi / 5), 50 + 21 * math.sin(-math.pi / 2 + i * 4 * math.pi / 5)) for i in range(6)]
    for p, q in zip(star_, star_[1:]):
        add(a, lambda k, p=p, q=q: (seg(p, q, 1), 1 if k else .3, 0))
    add(a, lambda k: (even([(-34 * max(.05, come[k]), 46), (-22 * come[k], 46 - 76 * come[k]), (0, 46 - 96 * come[k]), (22 * come[k], 46 - 76 * come[k]), (34 * max(.05, come[k]), 46)]), .3 * come[k], 1.4 * come[k]))
    for side in (-1, 1):
        add(a, lambda k, side=side: (even([(side * 6 * come[k], 46 - 88 * come[k]), (side * 30 * come[k], 46 - 112 * come[k]), (side * 20 * come[k], 46 - 76 * come[k])]), come[k], 0))
        add(a, lambda k, side=side: (lens(side * 12 - 7, 46 - 66 * come[k], side * -.25, 14 * max(.02, come[k]), 4 * come[k]), come[k], 0))
    for i in range(12):
        u = i * TAU / 12
        add(a, lambda k, u=u, i=i: (flame(71 * math.cos(u), 50 + 24.5 * math.sin(u), 5, (8 + (k + i) % 3 * 5) if k else 2), .9, 0))
    return a

def sealing():
    shut = [0, .25, .6, 1.0, 1.0]                            # bands close round a force and a lock sets
    a = [lambda k: (even([((18 if i % 2 else 34 - 18 * shut[k]) * math.cos(i * TAU / 16 + k * .8 * (k < 3)), (18 if i % 2 else 34 - 18 * shut[k]) * math.sin(i * TAU / 16 + k * .8 * (k < 3))) for i in range(16)]), .9, 0)]
    for n, u in enumerate((0, math.pi / 3, -math.pi / 3)):   # three bands cross over it
        def band(k, u=u, n=n):
            gap = 96 * (1 - min(1, shut[k] * 1.6 - n * .2 if shut[k] * 1.6 > n * .2 else 0))
            c, s = math.cos(u), math.sin(u)
            at = lambda x, y: (x * c - y * s, x * s + y * c)
            return even([at(-62, gap - 5), at(62, gap - 5), at(62, gap + 5), at(-62, gap + 5)]), .35 if gap < 40 else .1, 1
        a.append(band)
    add(a, lambda k: (circle(0, 0, 66), 0, 3 if k >= 3 else .8))
    add(a, lambda k: (circle(0, 0, 80), 0, 1 if k >= 3 else 0))
    add(a, lambda k: (box(0, 8, 30 if k >= 3 else .2, 24 if k >= 3 else .2), 1, 0))
    add(a, lambda k: (sector(0, -4, 8 if k >= 3 else .1, 12 if k >= 3 else .2, math.pi, TAU), 1 if k >= 3 else 0, 0))
    for i in range(8):
        u = i * TAU / 8 + .39
        add(a, lambda k, u=u: (poly(73 * math.cos(u), 73 * math.sin(u), 4.5 if k >= 3 else .2, 4, u), 1, 0))
    return a

def curses():
    creep = [0, .3, .65, 1.0, 1.0]                           # thorns wind round the mark and do not let go
    a = [lambda k: (vessel(0, 4, 1.25), .1 + .25 * creep[k], 1.6)]
    for side in (1, -1):
        def vine(k, side=side):
            f = lambda t: (side * 40 * math.sin(t * 3 * math.pi), 78 - 150 * t * max(.04, creep[k]))
            return line(curve(f, 70), 3), 1 if k else 0, 0
        a.append(vine)
        for n in range(8):
            t = (n + .5) / 8
            def thorn(k, side=side, t=t, n=n):
                here = creep[k] * 8 > n + .5
                x, y = side * 40 * math.sin(t * creep[k] * 3 * math.pi) if creep[k] else 0, 78 - 150 * t * max(.04, creep[k])
                way = 1 if x >= 0 else -1
                return even([(x, y - 4), (x + way * (13 if here else .3), y - 7), (x, y + 4)]), 1 if here else 0, 0
            a.append(thorn)
    add(a, lambda k: (even([(-12, -86), (0, -68), (12, -86), (0, -80)]), 1 if k >= 3 else 0, 0))
    return a

def purification():
    clean = [0, 14, 42, 76, 98]                              # light spreads out and the stains are gone
    a = []
    for i in range(16):
        u, r = i * 2.4, 22 + (i * 17) % 62
        x, y = r * math.cos(u), r * math.sin(u)
        add(a, lambda k, x=x, y=y, r=r, i=i: (blot(x, y, 8 + i % 4 * 2 if clean[k] < r else .2, i + 30, .35), .6, 0))
        add(a, lambda k, x=x, y=y, r=r: (diamond(x, y, 6 if 0 <= clean[k] - r < 30 else .2, 2), 0, 1 if 0 <= clean[k] - r < 30 else 0))
    for f, w in ((1.0, 2.2), (.82, 1), (.64, .6)):
        add(a, lambda k, f=f, w=w: (circle(0, 0, max(2, clean[k] * f)), 0, w if 0 < k < 4 else 0))
    add(a, lambda k: (circle(0, 0, [8, 12, 14, 14, 16][k]), 1, 0))
    for i in range(8):
        u = i * TAU / 8
        add(a, lambda k, u=u: (seg((22 * math.cos(u), 22 * math.sin(u)), ((22 + [2, 6, 12, 18, 30][k]) * math.cos(u), (22 + [2, 6, 12, 18, 30][k]) * math.sin(u)), 1.8), .9, 0))
    return a

SCENES = {"Soul control": soul_control, "Necromancy": necromancy, "Mediumship": mediumship, "Astral projection": astral_projection,
          "Possession": possession, "Reincarnation": reincarnation, "Summoning": summoning, "Sealing": sealing,
          "Curses": curses, "Purification": purification}

build("Soul & Spirit", "soul", COLORS[9], SCENES)
