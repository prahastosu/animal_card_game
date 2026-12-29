"""Morph cards for Elements & Materials, written to elements.html.

The shared shapes and Fire come from morph.py. Each scene is a list of actors; actor(k) gives
(outline, fill opacity, line width) at moment k = 0..4. Run from this folder with python3 -B.
"""
import html, math, pathlib, random, re, subprocess, sys, tempfile
from shapely.geometry import Polygon
from card_text import CARDS

SOURCE = pathlib.Path("geo.py").read_text()
exec(SOURCE.split("def read_list")[0])
exec(SOURCE[SOURCE.index("def outline"):SOURCE.index("def svg(")])
MORPH = pathlib.Path("morph.py").read_text()
exec(MORPH[MORPH.index("N, DUR ="):MORPH.index("def gravity")])
N = 192                      # fine outlines while building; each path is thinned when written out
random.seed(11)
TAU = 2 * math.pi

# ---- extra shapes ----------------------------------------------------------
def box(x, y, w, h, turn=0):
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return even([(x + dx * c - dy * s, y + dx * s + dy * c) for dx, dy in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))])

def line(pts, w=1.3):
    """An open stroke as a thin ribbon."""
    return even(list(pts) + [(x + w * .6, y + w) for x, y in reversed(pts)])

def curve(f, steps=40):
    return [f(i / steps) for i in range(steps + 1)]

def seg(a, b, w=1.3):
    return line(curve(lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), 8), w)

def lens(x, y, angle, length, width):
    """A leaf or petal from (x, y) outwards."""
    c, s = math.cos(angle), math.sin(angle)
    side = lambda sign: [(x + c * length * t - s * sign * width * math.sin(math.pi * t),
                          y + s * length * t + c * sign * width * math.sin(math.pi * t)) for t in (i / 20 for i in range(21))]
    return even(side(1) + side(-1)[::-1][1:-1])

def poly(x, y, r, sides, turn=0.0):
    return even([(x + r * math.cos(turn + TAU * i / sides), y + r * math.sin(turn + TAU * i / sides)) for i in range(sides)])

def dome(x, y, rx, ry):
    return even([(x + rx * math.cos(math.pi + math.pi * i / 30), y + ry * math.sin(math.pi + math.pi * i / 30)) for i in range(31)])

def bowl(x, y, rx, ry):
    return even([(x + rx * math.cos(math.pi * i / 30), y + ry * math.sin(math.pi * i / 30)) for i in range(31)])

def blot(x, y, r, seed, wobble=.22):
    a, b = random.Random(seed).uniform(0, TAU), random.Random(seed + 1).uniform(0, TAU)
    return even([(x + r * (1 + wobble * math.sin(3*t + a) * math.sin(5*t + b) + wobble * .5 * math.sin(2*t + b)) * math.cos(t),
                  y + r * (1 + wobble * math.sin(3*t + a) * math.sin(5*t + b) + wobble * .5 * math.sin(2*t + b)) * math.sin(t))
                 for t in (TAU * i / 60 for i in range(60))])

def add(actors, make, *args):
    actors.append(lambda k: make(k, *args))

# ---- scenes ----------------------------------------------------------------
def cold():
    grow = [.2, .55, .85, 1.0, 1.04]
    a = []
    for i in range(6):
        ang = i * TAU / 6 - math.pi / 2
        at = lambda d, u=ang: (d * math.cos(u), d * math.sin(u))
        add(a, lambda k, at=at: (seg(at(8), at(90 * grow[k]), 2.2), 1, 0))
        for d, length in ((32, 26), (54, 20), (72, 12)):
            for turn in (-.9, .9):
                add(a, lambda k, at=at, d=d, length=length, turn=turn, u=ang:
                    (lens(*at(d * grow[k]), u + turn, length * max(grow[k] - .15, .02), 2.4), .55, .6))
        add(a, lambda k, at=at: (poly(*at(94 * grow[k]), 1 + 4 * grow[k], 6), 0, 1))
    add(a, lambda k: (poly(0, 0, 8 + 8 * grow[k], 6, math.pi / 6), .2, 1.2))
    for i in range(10):
        x, y = random.uniform(-90, 90), random.uniform(-90, 60)
        add(a, lambda k, x=x, y=y: (diamond(x, y + k * 7, 2 + (k % 2), 1.6), .8, 0))
    return a

def water():
    a = []
    drop = [(-66, 11), (6, 11), (52, 2), (52, .2), (-70, 6)]
    add(a, lambda k: (flame(0, drop[k][0] + drop[k][1], drop[k][1] * 2, drop[k][1] * 3.4), 1, 0))
    for j in range(5):                                       # ripples spreading on the surface
        def ripple(k, j=j):
            r = max(0, (k - 1) * 30 - j * 17)
            return circle(0, 56, max(r, .5), max(r * .26, .2)), 0, 1.5 - r / 90 if r else 0
        a.append(ripple)
    for x, h in ((-30, 34), (-14, 56), (14, 50), (32, 30), (-46, 16), (48, 18)):
        def splash(k, x=x, h=h):
            r, y = (3.6, 56 - h) if k == 2 else (2.2, 56 - h * .45) if k == 3 else (.1, 56)
            return circle(x * (1 + (k == 3) * .5), y, r), 1, 0
        a.append(splash)
    for row, alpha in ((74, .7), (84, .45), (94, .25)):
        add(a, lambda k, row=row, alpha=alpha: (line(curve(lambda t: (-90 + 180 * t, row + 4 * math.sin(t * 3 * TAU + k * 1.3 + row))), 1.4), alpha, 0))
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
    a = []
    def blade(k):                                            # a bead of metal drawn out into a blade
        half = [24, 14, 11, 11, 11][k]
        top = [-24, -58, -92, -92, -92][k]
        low = [24, 30, 28, 28, 28][k]
        return even([(0, top), (half, top + (low - top) * [.5, .3, .16, .16, .16][k]), (half * .72, low), (-half * .72, low), (-half, top + (low - top) * [.5, .3, .16, .16, .16][k])]), 1, 0
    a.append(blade)
    add(a, lambda k: (seg((0, [0, -40, -76, -76, -76][k]), (0, [1, 24, 22, 22, 22][k]), 1.2) , 0 if k < 2 else .9, 0))
    add(a, lambda k: (box(0, 33, [8, 24, 58, 58, 58][k], 7), 1, 0))
    add(a, lambda k: (box(0, [20, 46, 54, 54, 54][k], 8, [4, 16, 32, 32, 32][k]), .75, 0))
    add(a, lambda k: (diamond(0, [22, 58, 77, 77, 77][k], [2, 6, 9, 9, 9][k]), 1, 0))
    add(a, lambda k: (diamond(13, -50, [.1, .1, .1, 11, 3][k], 1.9), 1, 0))        # the glint
    for i in range(10):
        ang = i * TAU / 10
        def shard(k, ang=ang):
            u, r = ang + k * .5, [58, 62, 70, 74, 78][k]
            return lens(r * math.cos(u), r * math.sin(u), u + math.pi / 2, [20, 16, 12, 12, 12][k], 3), .45, .7
        a.append(shard)
    for r in (64, 84):
        add(a, lambda k, r=r: (circle(0, 0, r), 0, .5 if k else .1))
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
    shape = [(46, 46), (88, 22), (26, 78), (64, 34), (46, 46)]
    a = []
    for s, alpha, w in ((1.0, .1, 1.8), (.78, 0, 1.1), (.56, 0, .8)):
        add(a, lambda k, s=s, alpha=alpha, w=w: (circle(0, 0, shape[k][0] * s, shape[k][1] * s), alpha, w))
    add(a, lambda k: (circle(0, 0, shape[k][0] * .3, shape[k][1] * .3), 1, 0))
    for i in range(8):                                       # elastic ties out to the frame
        u = i * TAU / 8
        def tie(k, u=u):
            inner = (shape[k][0] * math.cos(u), shape[k][1] * math.sin(u))
            outer = (92 * math.cos(u), 92 * math.sin(u))
            mid = lambda t: (inner[0] + (outer[0] - inner[0]) * t - math.sin(u) * 7 * math.sin(t * TAU) * (1 if k % 2 else -1),
                             inner[1] + (outer[1] - inner[1]) * t + math.cos(u) * 7 * math.sin(t * TAU) * (1 if k % 2 else -1))
            return line(curve(mid, 20), 1), .8, 0
        a.append(tie)
        add(a, lambda k, u=u: (circle(92 * math.cos(u), 92 * math.sin(u), 3.5), 1, 0))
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
COLOR, SCALE = "#a63d1c", 4

# ---- page ------------------------------------------------------------------
def length(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:] + pts[:1]))

def anim(attr, values, mode=""):
    return (f'<animate attributeName="{attr}" dur="{DUR}s" repeatCount="indefinite"{mode} '
            f'keyTimes="{";".join(f"{t:g}" for t in TIMES)}" values="{";".join(values)}"/>')

EASE = f" calcMode='spline' keySplines='{';'.join(['.45 0 .25 1'] * (len(TIMES) - 1))}'"

def changing(attr, values):
    """An attribute that never changes needs no animation."""
    return ("", values[0]) if len(set(values)) == 1 else (anim(attr, values, EASE), values[0])

def card(title, scene):
    key = slug(title)
    source, actors = logo_pieces(key, COLOR), scene()
    moving = ""
    for i in range(max(len(source), len(actors))):
        shape, fill = source[i % len(source)]
        states = [actors[i](k) for k in range(5)] if i < len(actors) else [(circle(0, 0, .1), 0.0, 0)] * 5
        rest, point = (shape, fill, 1, 0), (circle(0, 0, 2.5), COLOR, 1, 0)
        frames = [rest, rest, point] + [(p, COLOR, o, w) for p, o, w in states] + [point, rest, rest]
        # only as many points as the longest outline needs, in whole numbers on a 4x canvas
        n = max(16, min(96, int(max(length(f[0]) for f in frames) / 7)))
        d = ["M" + " ".join(f"{round(x*SCALE)} {round(y*SCALE)}" for x, y in (f[0][i_ * N // n] for i_ in range(n))) + "Z" for f in frames]
        parts = [changing("fill", [f[1] for f in frames]), changing("fill-opacity", [f"{f[2]:.2g}" for f in frames]),
                 changing("stroke-width", [f"{f[3]*SCALE:.2g}" for f in frames])]
        moving += (f'<path d="{d[0]}" fill="{parts[0][1]}" fill-opacity="{parts[1][1]}" stroke-width="{parts[2][1]}">'
                   f'{anim("d", d, EASE)}{"".join(p[0] for p in parts)}</path>')
    whole = flatten(POWERS[key])
    big = f'transform="scale({SCALE})" fill="{COLOR}" fill-rule="evenodd" d="{whole}"'
    show = lambda v: (f'<animate attributeName="opacity" dur="{DUR}s" repeatCount="indefinite" calcMode="discrete" '
                      f'keyTimes="0;.12;.93;1" values="{v}"/>')
    half = 110 * SCALE
    return (f'<article><h2>{html.escape(title)}</h2><svg viewBox="-{half} -{half} {2*half} {2*half}" role="img" aria-label="{html.escape(title)}">'
            f'<path class="still" {big}/><g class="live" stroke="{COLOR}" stroke-linejoin="round"><path stroke="none" {big}>{show("1;0;1;1")}</path>'
            f'<g opacity="0">{show("0;1;0;0")}{moving}</g></g></svg><hr><p>{html.escape(CARDS[title][1])}</p></article>')

STYLE = f"""body{{margin:0;padding:20px;background:#17151a;color:#f6f1e7;display:flex;flex-wrap:wrap;gap:28px;justify-content:center;font:italic 15px/1.55 Georgia,serif;text-align:center}}
h1{{width:100%;margin:6px 0;font:400 16px Georgia,serif;text-transform:uppercase;letter-spacing:.3em}}
article{{box-sizing:border-box;width:min(340px,100%);padding:26px 26px 30px;background:{BG};color:#3a3632;border-radius:6px;outline:1px solid {COLOR};outline-offset:-10px}}
h2{{margin:6px 0 0;color:{COLOR};font:400 17px/1.4 Georgia,serif;text-transform:uppercase;letter-spacing:.32em;text-indent:.32em}}
svg{{width:100%;aspect-ratio:1;margin:8px 0}}hr{{width:46px;border:0;border-top:1px solid {COLOR};margin:0 auto 12px}}p{{margin:0 8px}}
.live{{display:none}}@media (prefers-reduced-motion:no-preference){{.live{{display:inline}}.still{{display:none}}}}"""
# cards off the screen stop moving, to save the phone's battery and keep scrolling smooth
PAUSE = ("<script>const seen=new IntersectionObserver(es=>es.forEach(e=>e.target[e.isIntersecting?'unpauseAnimations':'pauseAnimations']()));"
         "document.querySelectorAll('svg').forEach(s=>seen.observe(s))</script>")
page = (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        f'<title>Elements &amp; Materials</title><style>{STYLE}</style><h1>Elements &amp; Materials</h1>'
        + "".join(card(t, s) for t, s in SCENES.items()) + PAUSE)
pathlib.Path("elements.html").write_text(page)

RENDER = """
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[1];
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1860, height: 1500 } });
  const errors = [];
  page.on('console', m => m.type() === 'error' && errors.push(m.text()));
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + process.cwd() + '/elements.html');
  await page.waitForTimeout(300);
  for (const [i, t] of [3.3, 4.51, 5.72, 6.93, 8.14].entries()) {
    await page.evaluate(t => document.querySelectorAll('svg').forEach(s => { s.pauseAnimations(); s.setCurrentTime(t); }), t);
    await page.screenshot({ path: `${dir}/k${i}.png`, fullPage: true });
  }
  await page.setViewportSize({ width: 390, height: 700 });
  await page.reload();
  await page.waitForTimeout(400);
  const paused = await page.$$eval('svg', s => [s[0].animationsPaused(), s[s.length - 1].animationsPaused()]);
  if (paused[0] || !paused[1]) throw new Error('off-screen pause wrong: ' + paused);
  if (errors.length) throw new Error(errors[0]);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  if (!await page.$$eval('.live', g => g.every(x => getComputedStyle(x).display === 'none'))) throw new Error('reduced motion still animates');
  await b.close();
})();
"""
with tempfile.TemporaryDirectory() as tmp:
    out = sys.argv[1] if len(sys.argv) > 1 else tmp
    subprocess.run(["node", "-e", RENDER, out], check=True)
print(f"{len(SCENES)} element cards ok, {len(page)/1e6:.2f} MB")
