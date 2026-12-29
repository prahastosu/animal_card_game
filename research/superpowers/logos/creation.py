"""Morph cards for Creation & Objects, written to creation.html. Run with python3 -B."""
from engine import *

def vase(x, y, s):
    return even([(x + s * px, y + s * py) for px, py in ((-12, -40), (12, -40), (8, -26), (22, -8), (26, 12), (16, 34), (10, 40), (-10, 40), (-16, 34), (-26, 12), (-22, -8), (-8, -26))])

def conjuration():
    made = [0, 0, .35, .8, 1.0]                              # out of empty air, an object
    a = [lambda k: (circle(0, 58, 62, 14), .07, 1.2), lambda k: (circle(0, 58, 44, 10), 0, .8)]
    add(a, lambda k: (vase(0, 0, max(.02, made[k]) * 1.15), .25 * min(1, made[k] * 2), 1.8 * made[k]))
    add(a, lambda k: (vase(0, 6, max(.02, made[k]) * .55), made[k], 0))
    for i in range(34):
        u, r = i * 2.4, 20 + (i * 7) % 40
        def spark(k, u=u, r=r, i=i):
            pull = [1.9, 1.3, .9, .9, 1.5][k]
            x, y = r * pull * math.cos(u + k * .7), r * pull * math.sin(u + k * .7)
            return diamond(x, y, 1.5 + i % 3 if 0 < k < 4 or k == 0 and i % 4 == 0 else .2, 1.8), .9, 0
        a.append(spark)
    return a

def transmutation():
    front = [-80, -40, 0, 40, 80]                            # a line passes, and lead becomes gold
    a = []
    bars = ((-30, 34), (30, 34), (0, -6))
    for x, y in bars:
        shape = [(x - 30, y + 17), (x - 20, y - 17), (x + 20, y - 17), (x + 30, y + 17)]
        add(a, lambda k, shape=shape: (even(shape), .12, 1.6))
        for n in range(4):
            x0 = x - 18 + n * 9
            add(a, lambda k, x0=x0, y=y: (box(x0 + 4, y, 8, 22), 1 if x0 < front[k] else .15, 0))
    add(a, lambda k: (line([(front[k], -54), (front[k] - 12, 62)], 2), .9 if 0 < k < 4 else 0, 0))
    for i, (x, y) in enumerate(((-52, -46), (-8, -66), (38, -48), (60, -12), (-62, 0))):
        add(a, lambda k, x=x, y=y: (even([(x, y - 9), (x + 2, y - 2), (x + 9, y), (x + 2, y + 2), (x, y + 9), (x - 2, y + 2), (x - 9, y), (x - 2, y - 2)]) if x < front[k] else circle(x, y, .2), .9, 0))
    return a

def erasure():
    # one thing of three is wiped out of the world; the others never notice
    gone = [0, .2, .55, 1.0, 1.0]
    a = [lambda k: (poly(-60, 30, 24, 3, -math.pi / 2), .5, 1.6), lambda k: (box(60, 32, 38, 38), .5, 1.6)]
    for row in range(9):
        for col in range(5):
            x, y = -20 + col * 10, -38 + row * 10
            left = lambda k, row=row, col=col: gone[k] * 11 > row + col * .4 + .5
            add(a, lambda k, x=x, y=y, left=left: (box(x, y, .2 if left(k) else 10.6, .2 if left(k) else 10.6), 0 if left(k) else .75, 0))
    for i in range(28):                                               # the dashed space where it was
        u = i * TAU / 28
        add(a, lambda k, u=u: (seg((31 * math.cos(u), 2 + 52 * math.sin(u)), (31 * math.cos(u + .12), 2 + 52 * math.sin(u + .12)), 1.6), .8 if k >= 3 else 0, 0))
    add(a, lambda k: (line([(-90, 56), (90, 56)], 1.4), .8, 0))
    add(a, lambda k: (box(0, -50 + 96 * gone[k], 78, 7), .9 if 0 < k < 3 else 0, 0))
    return a

def decay():
    rot = [0, .14, .3, .46, .6]                            # a column rots from the top and is left a crumbling stump
    a = []
    for row in range(8):
        for col in range(3):
            x, y = -20 + col * 20, -64 + row * 18
            start = (row * 3 + col * 5) % 7 / 14 + row * .06
            def brick(k, x=x, y=y, start=start, col=col, row=row):
                f = max(0, min(1, (rot[k] - start) * 2.4))
                nx = x + f * ((col - 1) * (14 + (8 - row) * 5) + (row % 3 - 1) * 8)
                ny = y + f * (68 - y - (row * 7 + col * 3) % 14)
                return box(nx, ny, 18 * (1 - f * .45), 16 * (1 - f * .5), f * (row * 47 + col * 80)), .7 - f * .25, .8
            a.append(brick)
    add(a, lambda k: (box(0, -76, 80 if rot[k] < .4 else .2, 8 if rot[k] < .4 else .2), 1, 0))
    add(a, lambda k: (line([(-86, 76), (86, 76)], 1.8), .9, 0))
    return a

def repair():
    apart = [1.0, .75, .4, .12, 0]                           # broken pottery finds its place, seams in bright line
    a = []
    pts = [(-42, -34), (-12, -48), (30, -40), (50, -4), (36, 38), (2, 52), (-34, 36), (-52, 2)]
    mid = (2, -2)
    moves = ((-18, -34, -.5), (30, -36, .7), (44, -2, -.4), (34, 34, .6), (4, 40, -.7), (-36, 32, .5), (-46, 4, -.6), (-34, -26, .4))
    for i, (dx, dy, turn) in enumerate(moves):
        p, q = pts[i], pts[(i + 1) % 8]
        def shard(k, p=p, q=q, dx=dx, dy=dy, turn=turn, i=i):
            cx, cy = (p[0] + q[0] + mid[0]) / 3, (p[1] + q[1] + mid[1]) / 3
            f, t = apart[k], turn * apart[k]
            move = lambda v: (cx + (v[0] - cx) * math.cos(t) - (v[1] - cy) * math.sin(t) + dx * f, cy + (v[0] - cx) * math.sin(t) + (v[1] - cy) * math.cos(t) + dy * f)
            return even([move(mid), move(p), move(q)]), .25 + i % 3 * .15, .9
        a.append(shard)
        add(a, lambda k, p=p: (seg(mid, p, 1.8) if k >= 3 else circle(*mid, .2), 1 if k >= 3 else 0, 0))
    for r in (66, 80):
        add(a, lambda k, r=r: (circle(*mid, r if k == 4 else 4), 0, .7 if k == 4 else 0))
    return a

def animation():
    # a small wooden doll lifts itself off the shelf and dances
    pose = [(0, 0, 0), (-10, .3, -.2), (-20, 1.2, .5), (-6, -.6, 1.3), (-18, 1.4, 1.4)]
    a = [lambda k: (line([(-80, 68), (80, 68)], 2), .9, 0)]
    add(a, lambda k: (circle(0, -36 + pose[k][0] * 1.2, 15), .3, 1.6))
    add(a, lambda k: (box(0, -2 + pose[k][0], 26, 40, pose[k][1] * 4), .45, 1.2))
    def limb(k, x, y, angle, length):
        start = (x, y + pose[k][0])
        end = (start[0] + length * math.sin(angle), start[1] + length * math.cos(angle))
        return start, end
    for side, which in ((-1, 1), (1, 2)):
        for x, y, length, base, amount in ((13, -18, 32, .25, 1.6), (8, 18, 34, .1, .5)):
            angle = lambda k, side=side, which=which, base=base, amount=amount: side * (base + amount * abs(pose[k][which]))
            add(a, lambda k, side=side, x=x, y=y, length=length, angle=angle: (seg(*limb(k, side * x, y, angle(k), length), 5), 1, 0))
            add(a, lambda k, side=side, x=x, y=y, length=length, angle=angle: (circle(*limb(k, side * x, y, angle(k), length)[1], 4.5), 1, 0))
    for n, (x, y) in enumerate(((-64, -50), (60, -62), (68, 10), (-70, 14))):
        add(a, lambda k, x=x, y=y, n=n: (lens(x, y, -.7 + n + k * .5, 14 if k >= 2 else .3, 3.5 if k >= 2 else .1), .8, 0))
    return a

def technopathy():
    live = [0, 1, 2, 3, 3]                                   # a thought travels the circuit and wakes it
    a = [lambda k: (box(0, 0, 48, 48), .15, 1.8), lambda k: (box(0, 0, 20, 20), 1, 0)]
    for side in range(4):
        u = side * math.pi / 2
        turn = lambda p, u=u: (p[0] * math.cos(u) - p[1] * math.sin(u), p[0] * math.sin(u) + p[1] * math.cos(u))
        for x, bend in ((-14, -34), (0, 0), (14, 34)):
            path_ = [turn(p) for p in ((x, -24), (x, -44), (x + bend, -60 - abs(bend) * .2), (x + bend, -80 + abs(x)))]
            add(a, lambda k, path_=path_: (line(path_, 1.4), .9 if k else .25, 0))
            add(a, lambda k, path_=path_: (circle(*path_[3], 4.5), 1 if k >= 2 else .1, 1.2))
            add(a, lambda k, path_=path_: (box(*path_[min(live[k], 3)], 7 if 0 < k < 4 else .2, 7 if 0 < k < 4 else .2, 45), 1, 0))
    return a

def hardness_change():
    soft = [0, .5, 1.0, 1.0, 0]                              # steel sags like clay, then sets hard again
    a = []
    for y in (-40, 4):
        add(a, lambda k, y=y: (line(curve(lambda t: (-76 + 152 * t, y + soft[k] * (26 + (y > 0) * 14) * math.sin(math.pi * t) ** 2)), 9 - soft[k] * 2), 1 - soft[k] * .45, soft[k]))
    for side in (-1, 1):
        add(a, lambda k, side=side: (box(side * 82, 4, 10, 132), .35, 1.2))
    add(a, lambda k: (circle(0, [-66, -38, -10, -8, -70][k], 14), .9, 0))     # the weight that shows it
    add(a, lambda k: (line(curve(lambda t: (-76 + 152 * t, 66 + soft[k] * 4 * math.sin(t * 9 + k))), 2), .7, 0))
    for i in range(3):
        add(a, lambda k, i=i: (flame(-30 + i * 30, 30 + soft[k] * 24 + 20 + (k * 6 + i * 4) % 12, 6, 10 if soft[k] == 1 else .2), .7 if soft[k] == 1 else 0, 0))
    return a

def structure_control():
    slide = [0, 1, 2, 3, 3]                                  # rooms slide and a way through opens
    a = []
    # (from, to): three rooms leave the middle row, so a corridor appears across it
    for (col, row), goal in (((0, 0), (0, 0)), ((1, 1), (1, 0)), ((2, 1), (2, 0)), ((0, 1), (0, 2)), ((1, 2), (1, 2))):
            def room(k, col=col, row=row, goal=goal, part=0):
                f = slide[k] / 3
                return -52 + 52 * (col + (goal[0] - col) * f), -52 + 52 * (row + (goal[1] - row) * f)
            add(a, lambda k, room=room: (box(*room(k), 46, 46), .12, 2.4))
            add(a, lambda k, room=room: (box(*room(k), 26, 26), .35, .8))
            add(a, lambda k, room=room: (box(room(k)[0], room(k)[1] + 6, 9, 14), 1, 0))
    add(a, lambda k: (box(0, 0, 164, 164), 0, 1.2))
    add(a, lambda k: (line([(-78, 0), (-20, 0), (0, 0), (20, 0), (78, 0)], 2) if k >= 3 else circle(-78, 0, .2), 1 if k >= 3 else 0, 0))
    return a

def enchanting():
    stored = [0, .25, .6, 1.0, 1.0]                          # marks of power settle into a blade and stay
    a = [lambda k: (even([(0, -86), (13, -62), (10, 34), (-10, 34), (-13, -62)]), .1, 1.6)]
    add(a, lambda k: (box(0, 40, 54, 9), 1, 0))
    add(a, lambda k: (box(0, 60, 9, 30), .6, 0))
    add(a, lambda k: (diamond(0, 82, 9, 1.2), 1, 0))
    for i in range(5):
        y, sides = -54 + i * 19, (3, 4, 20, 4, 3)[i]
        def rune(k, i=i, y=y, sides=sides):
            f = min(1, max(0, stored[k] * 2.2 - i * .2))
            x = (1 - f) * (64 if i % 2 else -64)
            return poly(x, y - (1 - f) * 10, 6.5, sides, math.pi / 4 if i == 1 else -math.pi / 2), .3 + .7 * f, 1
        a.append(rune)
    add(a, lambda k: (even([(0, -94), (21, -66), (18, 30), (-18, 30), (-21, -66)]), 0, .9 if k >= 3 else 0))
    for i in range(10):
        u = i * TAU / 10
        add(a, lambda k, u=u: (seg((34 * math.cos(u), -22 + 74 * math.sin(u)), ((34 + (14 if k == 4 else 1)) * math.cos(u), -22 + (74 + (14 if k == 4 else 1)) * math.sin(u)), 1.2), .9 if k == 4 else 0, 0))
    return a

def picture_crossing():
    out = [0, .15, .45, .8, 1.0]                             # a drawn bird climbs out of its frame
    a = [lambda k: (box(-26, -6, 108, 128), .06, 3), lambda k: (box(-26, -6, 94, 114), 0, .8)]
    add(a, lambda k: (line([(-72, 34), (-50, 6), (-34, 22), (-14, -4), (20, 34)], 1.6), .7, 0))
    add(a, lambda k: (circle(-48, -40, 9), .3, 1))
    at = lambda k: (-30 + 96 * out[k], -12 - 34 * out[k])
    add(a, lambda k: (lens(at(k)[0] - 14, at(k)[1] + 4, -.3, 28 + 8 * out[k], 7 + 2 * out[k]), .4 + .6 * out[k], 1))
    for side in (-1, 1):
        add(a, lambda k, side=side: (even([(at(k)[0] - 4, at(k)[1]), (at(k)[0] - 20 - 8 * side, at(k)[1] + side * (10 + 24 * out[k]) * (1 if k != 3 else .4)), (at(k)[0] + 6, at(k)[1] + side * 4)]), .5 + .5 * out[k], .8))
    add(a, lambda k: (diamond(at(k)[0] + 18 + 6 * out[k], at(k)[1] - 4, 4, .8), 1, 0))
    for n, r in enumerate((14, 24, 34)):
        add(a, lambda k, r=r, n=n: (circle(28, -30, r if 0 < k < 4 else 3, r * 1.3 if 0 < k < 4 else 3), 0, (1.2 - n * .3) if 0 < k < 4 else 0))
    return a

def mirror_control():
    step = [0, 0, .35, .75, 1.0]                             # the reflection stops copying and steps out
    a = [lambda k: (circle(34, 0, 44, 76), .06, 3), lambda k: (circle(34, 0, 36, 68), 0, .8)]
    for dx, dy in ((-10, -42), (-2, -52)):
        add(a, lambda k, dx=dx, dy=dy: (seg((34 + dx, dy), (34 + dx + 18, dy - 14), 1), .5, 0))
    def figure(x, lift, al):
        return [lambda k: (circle(x(k), -20 - lift(k), 10), al, .9),
                lambda k: (even([(x(k) - 15, 30 - lift(k)), (x(k) - 6, -6 - lift(k)), (x(k) + 6, -6 - lift(k)), (x(k) + 15, 30 - lift(k))]), al, .9)]
    a += figure(lambda k: -56, lambda k: 0, .9)
    a += figure(lambda k: 34 - 22 * step[k], lambda k: 24 * (k >= 3), .4)
    add(a, lambda k: (line([(-88, 80), (88, 80)], 1.4), .8, 0))
    for i, (x, y) in enumerate(((62, -52), (70, -12), (66, 34))):
        add(a, lambda k, x=x, y=y, i=i: (poly(x + step[k] * 12 * (i + 1) % 30, y, 6 if k >= 2 else .2, 3, k + i), .7, .8 if k >= 2 else 0))
    return a

SCENES = {"Conjuration": conjuration, "Transmutation": transmutation, "Erasure": erasure, "Decay": decay, "Repair": repair,
          "Animation": animation, "Technopathy": technopathy, "Hardness change": hardness_change, "Structure control": structure_control,
          "Enchanting": enchanting, "Picture crossing": picture_crossing, "Mirror control": mirror_control}

build("Creation & Objects", "creation", COLORS[8], SCENES)
