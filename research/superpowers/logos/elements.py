"""Morph cards for Elements & Materials, written to elements.html. Run with python3 -B."""
from engine import *

# ---- scenes ----------------------------------------------------------------
def cold():
    # the mercury drops, and ice grows up round everything
    level = [-44, -20, 4, 28, 40]
    ice = [0, .3, .65, 1.0, 1.0]
    a = [lambda k: (even([(-60, -68), (-52, -76), (-40, -76), (-32, -68), (-32, 36), (-24, 52), (-28, 68), (-46, 76), (-64, 68), (-68, 52), (-60, 36)]), .06, 1.8)]
    add(a, lambda k: (box(-46, (level[k] + 56) / 2, 10, 56 - level[k]), 1, 0))
    add(a, lambda k: (circle(-46, 58, 13), 1, 0))
    for y in (-52, -28, -4, 20):
        add(a, lambda k, y=y: (seg((-30, y), (-18, y), 1.4), .8, 0))
    for i, (x, h) in enumerate(((0, 46), (18, 78), (38, 58), (58, 96), (78, 40))):
        add(a, lambda k, x=x, h=h: (even([(x - 11, 76), (x - 4, 76 - h * ice[k] * .7), (x, 76 - max(.5, h * ice[k])), (x + 6, 76 - h * ice[k] * .6), (x + 11, 76)]), .3, 1.2 if k else 0))
    for i in range(6):
        u = i * TAU / 6 - math.pi / 2
        add(a, lambda k, u=u: (seg((42, -50), (42 + max(1, 30 * ice[k]) * math.cos(u), -50 + max(1, 30 * ice[k]) * math.sin(u)), 2), 1 if k else 0, 0))
        add(a, lambda k, u=u: (lens(42 + 14 * ice[k] * math.cos(u), -50 + 14 * ice[k] * math.sin(u), u + .8, 12 * max(.02, ice[k]), 2.2), .6 if k else 0, 0))
    add(a, lambda k: (line([(-84, 77), (90, 77)], 1.4), .8, 0))
    return a

def water():
    # water pulled up out of the pool into a great curling wave
    rise = [8, 40, 82, 104, 92]
    a = []
    for n, (al, w) in enumerate(((.35, 1.4), (.6, 1.2), (.9, 1))):
        def wave(k, n=n, al=al, w=w):
            h = rise[k] * (1 - n * .2)
            pts = [(-88, 62), (-60, 62 - h * .2), (-30, 62 - h * .7), (0, 62 - h), (30, 62 - h * .95), (48, 62 - h * .72),
                   (42, 62 - h * .55), (28, 62 - h * .62), (22, 62 - h * .72), (8, 62 - h * .66), (0, 62 - h * .4), (14, 62 - h * .12), (50, 62), (88, 62)]
            return even(pts), al, w
        a.append(wave)
    for i, (x, y) in enumerate(((58, -26), (68, -4), (56, 14), (72, 30), (44, -40), (66, 48))):
        add(a, lambda k, x=x, y=y, i=i: (flame(x + k * 2, y + (k + i) % 3 * 5, 7, 11) if k >= 2 else circle(x, 60, .2), 1, 0))
    for row, al in ((72, .7), (84, .4)):
        add(a, lambda k, row=row, al=al: (line(curve(lambda t: (-90 + 180 * t, row + 4 * math.sin(t * 3 * TAU + k * 1.3 + row))), 1.4), al, 0))
    return a

def air():
    a = []
    for i, (y, amp, curl) in enumerate(((-58, 9, 17), (-28, 13, 0), (2, 10, 21), (34, 14, 0), (62, 8, 15))):
        def gust(k, i=i, y=y, amp=amp, curl=curl):
            wave = lambda t: (-92 + 150 * t, y + amp * math.sin(t * TAU + k * 1.2 + i) * math.sin(math.pi * t / 2 + .2))
            pts = curve(wave)
            if curl:                                         # the end rolls into a curl
                ex, ey = pts[-1]
                pts += [(ex + curl * math.sin(u) * (1 - u / 11), ey - curl * (1 - math.cos(u)) * (1 - u / 11)) for u in (i / 6 for i in range(1, 30))]
            return line(pts, 1.5), .85 - i % 2 * .35, 0
        a.append(gust)
    for i in range(9):
        x, y = -80 + i * 21, random.uniform(-70, 70)
        add(a, lambda k, x=x, y=y, i=i: (lens((x + k * 24 + 92) % 184 - 92, y + 9 * math.sin(k + i), k * 1.1 + i, 11, 3.2), .9, 0))
    return a

def earth():
    rise = [.08, .55, 1.0, 1.04, 1.0]
    a = []
    for x, w, h, alpha in ((-34, 120, 104, .35), (36, 108, 82, .55), (-4, 92, 58, .85)):
        add(a, lambda k, x=x, w=w, h=h, alpha=alpha: (even([(x - w/2, 46), (x - w*.14, 46 - h*rise[k]*.72), (x, 46 - h*rise[k]),
                                                           (x + w*.18, 46 - h*rise[k]*.62), (x + w/2, 46)]), alpha, 0))
    for i in range(4):                                       # layers under the ground
        add(a, lambda k, i=i: (line(curve(lambda t: (-92 + 184 * t, 52 + i * 11 + 3 * math.sin(t * TAU * 1.5 + i * 1.7))), 1.2), .9 - i * .2, 0))
    for x, y, r in ((-70, -18, 9), (70, -36, 12), (-44, -64, 6), (38, -74, 8), (80, 4, 5), (-82, 14, 5)):
        add(a, lambda k, x=x, y=y, r=r: (poly(x, 40 + (y - 40) * rise[k] + 4 * math.sin(k + x), r, 5, k * .35 + x), .9, 0))
    return a

def metal():
    # liquid metal: a puddle stands up, hardens into a cog, then draws out into a blade
    a = []
    def body(k):
        if k == 0:
            pts = [(62 * math.cos(u), 58 + 14 * math.sin(u)) for u in (TAU * i / 48 for i in range(48))]
        elif k == 1:
            pts = [(34 * math.cos(u) * (1 + .1 * math.sin(5 * u)), 26 + 44 * math.sin(u)) for u in (TAU * i / 48 for i in range(48))]
        elif k in (2, 3):
            pts = [((52 if i % 4 < 2 else 38) * math.cos(TAU * i / 40 + k * .3), (52 if i % 4 < 2 else 38) * math.sin(TAU * i / 40 + k * .3)) for i in range(40)]
        else:
            pts = [(0, -90), (14, -66), (11, 30), (34, 30), (34, 40), (7, 40), (7, 68), (-7, 68), (-7, 40), (-34, 40), (-34, 30), (-11, 30), (-14, -66)]
        return even(pts), .85, 1.2
    a.append(body)
    add(a, lambda k: (circle(0, 0, 15 if k in (2, 3) else .2), 0, 3 if k in (2, 3) else 0))
    add(a, lambda k: (line(curve(lambda t: (-82 + 164 * t, 72 + 3 * math.sin(t * 9 + k))), 1.6), .8, 0))
    for i, (x, y) in enumerate(((-58, 36), (-40, 10), (48, 24), (62, 48), (-66, -10))):     # drops of it flying up to join
        add(a, lambda k, x=x, y=y, i=i: (circle(x * max(.3, 1 - k * .25), y - k * 6, 7 - i % 3 * 2 if k < 3 else .2), 1 if k < 3 else 0, 0))
    for p in ((-24, -30), (30, -62)):
        add(a, lambda k, p=p: (diamond(*p, 10 if k >= 3 else .2, 1.9), 1, 0))
    return a

def plants():
    grow = [.12, .4, .68, .9, 1.0]
    sway = lambda t: 9 * math.sin(t * math.pi * 1.6)
    stem = lambda k: (line(curve(lambda t: (sway(t * grow[k]), 84 - 140 * t * grow[k])), 2.6), 1, 0)
    a = [stem, lambda k: (line([(-70, 84), (70, 84)], 1.2), .7, 0)]
    for i, t in enumerate((.14, .28, .42, .56, .7)):
        for side in (-1, 1):
            def leaf(k, t=t, side=side, i=i):
                open_ = max(0, min(1, (grow[k] - t) / .25))
                ang = -math.pi / 2 + side * (.3 + .85 * open_)
                return lens(sway(t), 84 - 140 * t, ang, (40 - i * 4) * open_ + .5, (10 - i) * open_ + .2), .5, .8
            a.append(leaf)
    for i in range(8):
        def petal(k, i=i):
            bloom = [0, 0, .15, .7, 1][k]
            return lens(sway(grow[k]), 84 - 140 * grow[k], i * TAU / 8 + k * .08, 28 * bloom + .5, 8 * bloom + .2), .35, .9
        a.append(petal)
    add(a, lambda k: (circle(sway(grow[k]), 84 - 140 * grow[k], [2, 3, 5, 7, 8][k]), 1, 0))
    return a

def fungi():
    grow = [.1, .45, .8, 1.0, 1.02]
    a = [lambda k: (line([(-88, 66), (88, 66)], 1.2), .7, 0)]
    for x, size, delay in ((-46, .66, 1), (4, 1.0, 0), (52, .5, 2)):
        g = lambda k, delay=delay: grow[max(0, k - delay)]
        add(a, lambda k, x=x, s=size, g=g: (even([(x - 9*s, 66), (x - 6*s, 66 - 56*s*g(k)), (x + 6*s, 66 - 56*s*g(k)), (x + 11*s, 66)]), .35, .9))
        add(a, lambda k, x=x, s=size, g=g: (dome(x, 66 - 54*s*g(k), 46*s*g(k) + 2, 44*s*g(k) + 2), .9, 0))
        for dx, dy, r in ((-20, -14, 5), (4, -28, 6), (22, -10, 4)):
            add(a, lambda k, x=x, s=size, g=g, dx=dx, dy=dy, r=r: (circle(x + dx*s*g(k), 66 - 54*s*g(k) + dy*s*g(k), r*s*g(k) + .1), .55, 0))
        for dx in (-16, -8, 8, 16):
            add(a, lambda k, x=x, s=size, g=g, dx=dx: (seg((x + dx*.4*s, 66 - 52*s*g(k)), (x + dx*1.9*s*g(k), 66 - 55*s*g(k)), .7), .8, 0))
    for i in range(16):
        x, y = random.uniform(-85, 85), random.uniform(-80, 0)
        add(a, lambda k, x=x, y=y, i=i: (circle(x + 6 * math.sin(k + i), y + 26 - k * 9, .1 if k < 2 else 1.2 + i % 3 * .7), .8, 0))
    return a

def fibre():
    reach = [.15, .45, .75, 1.0, 1.0]
    spoke = [i * TAU / 10 - math.pi / 2 for i in range(10)]
    at = lambda u, r: (r * math.cos(u), r * math.sin(u))
    a = []
    for u in spoke:
        add(a, lambda k, u=u: (seg((0, 0), at(u, 96 * reach[k]), .9), 1, 0))
    for j, r in enumerate((14, 28, 43, 59, 76)):
        def ring_(k, j=j, r=r):                              # each thread sags between the spokes
            seen = 1 if reach[k] * 96 >= r else 0
            pts = []
            for u in spoke + [spoke[0] + TAU]:
                pts.append(at(u, r))
                pts.append(at(u + TAU / 20, r * .9))
            pts = pts[:-1]
            return line(pts if seen else [(x * .05, y * .05) for x, y in pts], .8), seen * .8, 0
        a.append(ring_)
    for i, (u, r) in enumerate(((1, 59), (4, 43), (6, 76), (8, 28))):
        add(a, lambda k, u=u, r=r: (circle(*at(spoke[u], r), [.1, .1, .1, 4, 3.4][k]), 1, 0))
    return a

def ink_and_paint():
    spread = [0, 0, .55, .85, 1.0]
    a = []
    fall = [(-80, 7), (-6, 12), (0, .1), (0, .1), (-80, .1)]
    add(a, lambda k: (flame(0, fall[k][0] + fall[k][1], fall[k][1] * 2, fall[k][1] * 3.2), 1, 0))
    for r, alpha, seed in ((66, .16, 3), (52, .24, 9), (38, .4, 5), (24, .7, 12), (11, 1.0, 8)):
        add(a, lambda k, r=r, alpha=alpha, seed=seed: (blot(0, 0, max(r * spread[k], .3), seed, .2), alpha, 0))
    for i in range(14):
        u, far = i * TAU / 14 + random.uniform(-.2, .2), random.uniform(62, 92)
        add(a, lambda k, u=u, far=far, i=i: (circle(far * spread[k] * math.cos(u), far * spread[k] * math.sin(u), (1.6 + i % 4) * spread[k] + .1), .9, 0))
    def stroke(k):                                           # one brush sweep
        end = [.02, .02, .1, .65, 1.0][k]
        top = curve(lambda t: (-84 + 168 * t * end, 74 - 30 * math.sin(t * end * math.pi) - 8 * math.sin(math.pi * t)))
        under = curve(lambda t: (-84 + 168 * t * end, 74 - 30 * math.sin(t * end * math.pi) + 8 * math.sin(math.pi * t)))
        return even(top + under[::-1][1:-1]), .75 if k > 1 else 0, 0
    a.append(stroke)
    return a

def oil_and_wax():
    melt = [0, .25, .5, .75, 1.0]
    top = lambda k: -24 + 30 * melt[k]
    flick = [0, 5, -4, 6, -3]
    a = [lambda k: (even([(-24, top(k)), (-10, top(k) + 5), (8, top(k) + 2), (24, top(k) + 7), (24, 72), (-24, 72)]), .28, 1)]
    add(a, lambda k: (seg((0, top(k)), (0, top(k) - 12), 2), 1, 0))
    for w, h, alpha in ((30, 62, .25), (20, 46, .55), (10, 26, 1.0)):
        add(a, lambda k, w=w, h=h, alpha=alpha: (flame(0, top(k) - 8, w, h * (1 + flick[k] * .012), flick[k]), alpha, 0))
    for x, start, speed in ((-24, 6, 58), (22, 18, 40), (-9, 2, 26)):
        def drip(k, x=x, start=start, speed=speed):
            end = min(70, top(k) + start + speed * melt[k])
            return even([(x - 2, top(k) + 4), (x + 2, top(k) + 4), (x + 3, end - 6), (x + 5, end), (x, end + 5), (x - 5, end), (x - 3, end - 6)]), .85, 0
        a.append(drip)
    add(a, lambda k: (circle(0, 74, 26 + 46 * melt[k], 3 + 7 * melt[k]), .6, 0))
    for r in (30, 46, 62):
        add(a, lambda k, r=r: (circle(0, top(k) - 34, r + flick[k]), 0, .5))
    return a

def plastic_and_rubber():
    """A rubber sling: stretch, snap, and the ball flies."""
    sag = [0, 34, 58, -30, 10]                               # how far the band is pulled down (up when it snaps)
    ball = [(0, -13, 13, 13), (0, 21, 15, 11), (0, 43, 18, 9), (0, -52, 11, 16), (0, -82, 13, 13)]
    def band(dy, drop=0):
        def make(k):
            pts = curve(lambda t: (-58 + 116 * t, drop + sag[k] * (1 - abs(2 * t - 1) ** 1.6)))
            return line(pts, 3.2 - abs(sag[k]) / 30 + dy), 1 - dy * .2, 0
        return make
    a = [band(0), band(.4, 6)]
    for x in (-58, 58):                                      # the fork
        add(a, lambda k, x=x: (box(x, 34, 8, 74), .35, 1.2))
        add(a, lambda k, x=x: (circle(x, 2, 8), 1, 0))
    add(a, lambda k: (line([(-76, 72), (76, 72)], 2), .8, 0))
    add(a, lambda k: (circle(*ball[k]), .9, 0))
    for i, x in enumerate((-16, 0, 16)):                     # speed lines behind the ball
        add(a, lambda k, x=x, i=i: (seg((x, -30 + i % 2 * 8), (x, -30 + i % 2 * 8 + [1, 1, 1, 34, 26][k]), 1.4), .6 if k > 2 else 0, 0))
    for side in (-1, 1):                                     # the band trembles after letting go
        for n in (0, 1):
            add(a, lambda k, side=side, n=n: (line(curve(lambda t: (side * (72 + n * 9 + 5 * math.sin(math.pi * t)), -18 + 40 * t)), 1), .7 if k > 2 else 0, 0))
    return a

def food():
    a = [lambda k: (bowl(0, 34, 66, 40), .22, 1.2), lambda k: (line([(-74, 34), (74, 34)], 2), 1, 0),
         lambda k: (box(0, 78, 46, 6), 1, 0)]
    fruit = [(0, 20, 15), (-30, 22, 13), (30, 22, 13), (-16, 0, 14), (16, 0, 14), (0, -18, 13), (-46, 26, 9), (46, 26, 9)]
    for i, (x, y, r) in enumerate(fruit):                    # one becomes many
        def piece(k, i=i, x=x, y=y, r=r):
            here = i < [1, 3, 5, 8, 8][k]
            return circle(x if here else 0, y if here else 20, r if here else .2), [.95, .6, .75][i % 3], .8 if here else 0
        a.append(piece)
    for x in (-18, 4, 26):
        def steam(k, x=x):
            high = [2, 14, 30, 44, 52][k]
            return line(curve(lambda t: (x + 8 * math.sin(t * TAU + k + x), -36 - high * t)), 1.2), .55 if k else 0, 0
        a.append(steam)
    for x, y in ((8, -34), (-6, 14), (-30, -12), (32, -12)):
        add(a, lambda k, x=x, y=y: (lens(x, y, -.9, [1, 6, 12, 15, 15][k], [.2, 2, 4, 5, 5][k]), .9, 0))
    return a

def acid():
    eaten = [0, 0, .35, .7, .9]
    a = []
    for x, delay in ((-20, 0), (6, 1), (24, 2)):
        def drip(k, x=x, delay=delay):
            y = [-70, -30, 6, -76, -40][(k + delay) % 5]
            return flame(x, y, 11, 19), 1, 0
        a.append(drip)
    add(a, lambda k: (box(0, -88, 70, 8), .5, .8))
    for row in range(3):
        for col in range(9):                                 # the slab is eaten from the middle out
            x, y = -72 + col * 18, 26 + row * 18
            def tile(k, x=x, y=y, row=row):
                gone = max(0, min(1, eaten[k] * 2.1 - abs(x) / 70 - row * .28))
                return box(x + gone * 3, y + gone * 12, 16 * (1 - gone) + .2, 16 * (1 - gone) + .2, gone * 70), .85, 0
            a.append(tile)
    for i in range(12):
        x = random.uniform(-52, 52)
        add(a, lambda k, x=x, i=i: (circle(x + 4 * math.sin(k + i), 24 - ((k * 17 + i * 13) % 62), .1 if k < 2 else 2 + i % 3 * 1.5), 0, 0 if k < 2 else 1))
    return a

def scent():
    a = [lambda k: (bowl(0, 56, 30, 24), .35, 1.2), lambda k: (box(0, 84, 26, 6), 1, 0), lambda k: (line([(-36, 56), (36, 56)], 2), 1, 0)]
    for i, x in enumerate((-18, -6, 6, 18)):                 # wisps unwinding upwards
        def wisp(k, x=x, i=i):
            high = [6, 60, 100, 132, 140][k]
            f = lambda t: (x + x * t * 2.2 + (8 + 18 * t) * math.sin(t * 1.5 * TAU - k * 1.1 + i * 1.4), 50 - high * t)
            return line(curve(f, 60), 1.4), .9 - i % 2 * .35, 0
        a.append(wisp)
    for i in range(15):
        x, y = random.uniform(-70, 70), random.uniform(-80, 10)
        add(a, lambda k, x=x, y=y, i=i: (circle(x * (.3 + k * .18), y + 30 - k * 10, .1 if k < 2 else 1.3 + i % 3), .75, 0))
    for i in range(7):
        u = math.pi + (i + .5) * math.pi / 7
        add(a, lambda k, u=u: (lens(30 * math.cos(u) * .5, 56, u, 22, 5), .5, .7))
    return a

SCENES = {"Fire": fire, "Cold": cold, "Water": water, "Air": air, "Earth": earth, "Metal": metal, "Plants": plants,
          "Fungi": fungi, "Fibre": fibre, "Ink and paint": ink_and_paint, "Oil and wax": oil_and_wax,
          "Plastic and rubber": plastic_and_rubber, "Food": food, "Acid": acid, "Scent": scent}
build("Elements & Materials", "elements", "#a63d1c", SCENES)
