"""Morph cards for Senses, Knowledge & Skill, written to senses.html. Run with python3 -B."""
from engine import *

def eye(x, y, half, h):
    """An almond eye, `half` wide each way and `h` open."""
    top = [(x - half + 2 * half * i / 20, y - h * math.sin(math.pi * i / 20)) for i in range(21)]
    return even(top + [(px, 2 * y - py) for px, py in reversed(top)][1:-1])

def super_senses():
    a = [lambda k: (eye(0, 0, 34, [3, 12, 20, 20, 20][k]), .1, 1.6)]
    add(a, lambda k: (circle(0, 0, [2, 8, 12, 14, 14][k]), .35, 1.2))
    add(a, lambda k: (circle(0, 0, [1, 3, 5, 7, 7][k]), 1, 0))
    for i in range(4):                                       # awareness reaching ever further
        for side in (-1, 1):
            u = 0 if side > 0 else math.pi
            add(a, lambda k, i=i, u=u: (sector(0, 0, 44 + i * 13, 46.5 + i * 13, u - .85, u + .85), (1 - i * .2) if k > i else 0, 0))
    for x, y in ((-58, -74), (20, -82), (66, -66), (-70, 66), (-6, 80), (62, 72)):   # tiny things, made out clearly
        add(a, lambda k, x=x, y=y: (circle(x, y, 2 if k < 2 else 4), .9, 0))
        add(a, lambda k, x=x, y=y: (circle(x, y, 9 if k >= 3 else 2), 0, .9 if k >= 3 else 0))
    return a

def precognition():
    step = [-72, -36, 0, 36, 72]
    a = [lambda k: (line([(-90, 30), (90, 30)], 1.6), .9, 0)]
    add(a, lambda k: (circle(step[k], 30, 12), 1, 0))        # where it is now
    for n, al in ((1, .6), (2, .35), (3, .18)):              # where it will be, seen early
        add(a, lambda k, n=n, al=al: (circle(min(84, step[k] + n * 30), 30, 12 - n * 1.5), al if step[k] + n * 30 <= 96 else 0, 1.2 if step[k] + n * 30 <= 96 else 0))
    add(a, lambda k: (eye(0, -46, 30, [2, 12, 16, 16, 16][k]), .1, 1.4))
    add(a, lambda k: (circle(step[k] * .12, -46, 6), 1, 0))
    for dx in (-10, 0, 10):
        add(a, lambda k, dx=dx: (seg((dx, -28), (min(84, step[k] + 60) + dx * .3, 14), .6), .4 if k else 0, 0))
    return a

def postcognition():
    back = [0, 1, 2, 3, 4]
    a = []
    add(a, lambda k: (poly(0, 34, 22, 6, 0), .3, 1.6))       # an object that remembers
    add(a, lambda k: (diamond(0, 34, 9, 1.3), 1, 0))
    for n, al in ((1, .75), (2, .55), (3, .38), (4, .24)):   # its past rises out of it
        def ghost(k, n=n, al=al):
            here = back[k] >= n
            return circle((n % 2 * 2 - 1) * n * 13 if here else 0, 34 - n * 27 if here else 34, 13 - n if here else .2), al if here else 0, 1 if here else 0
        a.append(ghost)
    for i in range(20):                                      # time running backwards round it
        u = -math.pi / 2 - i * TAU / 20
        add(a, lambda k, u=u, i=i: (circle(86 * math.cos(u), 86 * math.sin(u), 2.6), 1 if i <= k * 5 else .15, 0))
    add(a, lambda k: (seg((0, 34), (34 * math.cos(-math.pi / 2 - k * 1.3), 34 + 34 * math.sin(-math.pi / 2 - k * 1.3)), 1), .7, 0))
    return a

def clairvoyance():
    a = [lambda k: (eye(-58, 36, 28, 15), .1, 1.4), lambda k: (circle(-58, 36, 8), 1, 0)]
    reach = [0, .35, .7, 1.0, 1.0]
    add(a, lambda k: (line(curve(lambda t: (-42 + 88 * t * reach[k], 24 - 60 * t * reach[k] - 16 * math.sin(math.pi * t * reach[k]))), 1), .7 if k else 0, 0))
    add(a, lambda k: (circle(48, -40, [1, 6, 22, 38, 40][k]), .08, 1.6 if k else 0))
    for x, w, h in ((34, 12, 16), (50, 10, 26), (64, 13, 12)):    # a far place comes into view
        add(a, lambda k, x=x, w=w, h=h: (box(x, -26 - h / 2 if k >= 2 else -34, w if k >= 2 else .2, h if k >= 2 else .2), .5, .8 if k >= 2 else 0))
        add(a, lambda k, x=x, w=w, h=h: (even([(x - w / 2 - 2, -26 - h), (x, -34 - h), (x + w / 2 + 2, -26 - h)]), 1 if k >= 2 else 0, 0))
    add(a, lambda k: (line([(22, -26), (76, -26)], 1), .8 if k >= 2 else 0, 0))
    add(a, lambda k: (line([(-92, 78), (-20, 62), (30, 76), (92, 58)], 1.2), .5, 0))
    return a

def supernatural_sensing():
    seen = [0, .25, .6, 1.0, .9]                             # what was hidden starts to show
    a = [lambda k: (circle(0, 0, 9), 1, 0), lambda k: (circle(0, 0, 18), 0, 1)]
    for r in (32, 52, 74):
        add(a, lambda k, r=r: (circle(0, 0, r + (k % 3) * 4), 0, .6))
    for i, (x, y) in enumerate(((-58, -52), (62, -34), (-66, 38), (44, 62), (4, -76))):
        def spirit(k, x=x, y=y, i=i):
            s = seen[k]
            return flame(x, y + 14 + 3 * math.sin(k + i), 8 + 14 * s, 14 + 24 * s, 7 * math.sin(k * 2 + i)), .1 + .35 * s, .9 * s
        a.append(spirit)
        for dx in (-4, 4):
            add(a, lambda k, x=x, y=y, i=i, dx=dx: (circle(x + dx, y + 5 + 3 * math.sin(k + i), 2.2 if k >= 2 else .1), seen[k], 0))
    return a

def finding():
    turn = [-2.6, 1.9, -1.2, -.55, -.72]                     # the needle swings, then settles on it
    goal = (60, -54)
    a = [lambda k: (circle(-8, 12, 62), .06, 1.6), lambda k: (circle(-8, 12, 7), 1, 0)]
    for i in range(16):
        u = i * TAU / 16
        add(a, lambda k, u=u, i=i: (seg((-8 + (52 if i % 4 else 46) * math.cos(u), 12 + (52 if i % 4 else 46) * math.sin(u)),
                                        (-8 + 58 * math.cos(u), 12 + 58 * math.sin(u)), 1), .8, 0))
    for sign, al in ((1, 1.0), (-1, .35)):
        def needle(k, sign=sign, al=al):
            u = turn[k]
            at = lambda d, w: (-8 + sign * d * math.cos(u) - w * math.sin(u), 12 + sign * d * math.sin(u) + w * math.cos(u))
            return even([at(48, 0), at(0, 8), at(0, -8)]), al, .8
        a.append(needle)
    add(a, lambda k: (diamond(*goal, 12 if k >= 3 else 6, 1.3), 1 if k >= 2 else .25, 0))
    for r in (20, 29):
        add(a, lambda k, r=r: (circle(*goal, r if k >= 3 else 3), 0, .9 if k >= 3 else 0))
    return a

def truth_sense():
    # a written page is read line by line; what is false breaks apart
    scan = [-62, -38, 2, 42, 66]
    a = [lambda k: (box(0, 0, 124, 156), .05, 1.4)]
    for n, (y, wide) in enumerate(((-52, 88), (-28, 96), (-4, 76), (20, 92), (44, 84), (64, 52))):
        false = n in (2, 4)
        for part in range(4):
            x = -48 + part * wide / 4
            def word(k, x=x, y=y, wide=wide, n=n, false=false, part=part):
                read = scan[k] > y
                broke = read and false
                dy = (7 if part % 2 else -5) if broke else 0
                return box(x + wide / 8 - 2, y + dy, wide / 4 - 4, 6, (16 if part % 2 else -13) if broke else 0), .35 if broke or not read else 1, .9 if broke else 0
            a.append(word)
    add(a, lambda k: (line([(-76, scan[k]), (76, scan[k])], 1.8), .9 if 0 < k < 4 else 0, 0))
    for side in (-1, 1):
        add(a, lambda k, side=side: (diamond(side * 80, scan[k], 5 if 0 < k < 4 else .2, 1.4), 1, 0))
    return a

def appraisal():
    lens_at = [(-52, -40), (-12, -10), (14, 16), (0, 0), (0, 0)]
    a = []
    gem = [(-30, -20), (30, -20), (48, 4), (0, 56), (-48, 4)]
    add(a, lambda k: (even(gem), .18, 1.6))
    for p, q in (((-48, 4), (48, 4)), ((-30, -20), (-14, 4)), ((30, -20), (14, 4)), ((-14, 4), (0, 56)), ((14, 4), (0, 56))):
        add(a, lambda k, p=p, q=q: (seg(p, q, .8), .7, 0))
    add(a, lambda k: (circle(*lens_at[k], 26), .06, 2.6 if k < 3 else 0))
    add(a, lambda k: (seg((lens_at[k][0] + 18, lens_at[k][1] + 18), (lens_at[k][0] + 40, lens_at[k][1] + 40), 5), 1 if k < 3 else 0, 0))
    for i, (p, q) in enumerate((((-30, -20), (-72, -52)), ((30, -20), (72, -52)), ((0, 56), (64, 72)))):    # what it is, its worth, its flaw
        add(a, lambda k, p=p, q=q: (seg(p, q if k >= 3 else p, .9), .9 if k >= 3 else 0, 0))
        add(a, lambda k, q=q, i=i: (poly(*q, 10 if k >= 3 else .2, 4 if i == 0 else 3 if i == 2 else 20, -math.pi / 2), .9, 0))
    return a

def omnilingualism():
    glyphs = [(3, -math.pi / 2), (4, 0), (4, math.pi / 4), (6, 0), (20, 0), (5, -math.pi / 2), (3, math.pi / 2), (8, 0)]
    a = [lambda k: (circle(0, 0, 24), .15, 1.6)]
    for i in range(3):                                       # every tongue arrives as one plain meaning
        add(a, lambda k, i=i: (line([(-13, -8 + i * 8), (13 - i * 3, -8 + i * 8)], 2.4), 1 if k >= 2 else .25, 0))
    for n, (sides, turn) in enumerate(glyphs):
        u = n * TAU / 8
        def glyph(k, u=u, sides=sides, turn=turn, n=n):
            r = [86, 74, 60, 48, 72][k]
            return poly(r * math.cos(u + k * .22), r * math.sin(u + k * .22), 10 if k != 3 else 7, sides if k < 3 else 20, turn), .35 + n % 3 * .25, 1
        a.append(glyph)
        add(a, lambda k, u=u: (seg((([86, 74, 60, 48, 72][k] - 13) * math.cos(u + k * .22), ([86, 74, 60, 48, 72][k] - 13) * math.sin(u + k * .22)),
                                   (28 * math.cos(u), 28 * math.sin(u)), .8), .6 if k in (1, 2, 3) else 0, 0))
    return a

def super_intelligence():
    lit = [1, 2, 3, 4, 4]                                    # the answer is reached many moves ahead
    a = [lambda k: (circle(0, 72, 9), 1, 0)]
    previous = [(0, 72)]
    for depth, (count, y, spread) in enumerate(((2, 36, 46), (4, 2, 70), (8, -32, 80), (16, -64, 86))):
        here = [(-spread + 2 * spread * i / (count - 1), y) for i in range(count)]
        for i, (x, yy) in enumerate(here):
            px, py = previous[i // 2]
            best = i == [0, 1, 3, 7, 15][depth + 1] // 2 * 0 + (1, 2, 5, 11)[depth]
            add(a, lambda k, px=px, py=py, x=x, yy=yy, depth=depth, best=best: (seg((px, py), (x, yy), 1.8 if best else .7), (1 if best and k >= 3 else .55) if lit[k] > depth else .08, 0))
            add(a, lambda k, x=x, yy=yy, depth=depth, best=best: (circle(x, yy, (6 if best and k >= 3 else 4 - depth * .4) if lit[k] > depth else 1), 1 if lit[k] > depth else .2, 0))
        previous = here
    add(a, lambda k: (diamond((-86 + 172 * 11 / 15), -84, 10 if k == 4 else .2, 1.3), 1 if k == 4 else 0, 0))
    return a

def perfect_memory():
    a = []
    order = [(col, row) for row in range(6) for col in range(6)]
    for n, (col, row) in enumerate(order):                   # each thing kept, none ever lost
        x, y = -60 + col * 24, -60 + row * 24
        add(a, lambda k, x=x, y=y, n=n: (box(x, y, 17 if n < (k + 1) * 8 else 5, 17 if n < (k + 1) * 8 else 5), (.3 + (n % 4) * .22) if n < (k + 1) * 8 else .15, 0))
    add(a, lambda k: (box(0, 0, 156, 156), 0, 1.4))
    add(a, lambda k: (box(0, 0, 170, 170), 0, .6))
    return a

def instant_learning():
    a = []
    shape = lambda x, k, s: (poly(x, -14, 30 * s, 5, -math.pi / 2), poly(x, -14, 14 * s, 3, math.pi / 2))
    add(a, lambda k: (shape(-48, k, 1)[0], .2, 1.6))         # shown once
    add(a, lambda k: (shape(-48, k, 1)[1], 1, 0))
    built = [0, .0, .6, 1.0, 1.0]                            # and it is yours
    add(a, lambda k: (shape(48, k, max(.04, built[k]))[0], .2 if built[k] else 0, 1.6 if built[k] else 0))
    add(a, lambda k: (shape(48, k, max(.04, built[k]))[1], 1 if built[k] else 0, 0))
    for i in range(5):
        u = -math.pi / 2 + i * TAU / 5
        p = (-48 + 30 * math.cos(u), -14 + 30 * math.sin(u))
        q = (48 + 30 * math.cos(u), -14 + 30 * math.sin(u))
        add(a, lambda k, p=p, q=q, i=i: (circle(p[0] + (q[0] - p[0]) * min(1, k / 2), p[1] + (q[1] - p[1]) * min(1, k / 2) - 30 * math.sin(math.pi * min(1, k / 2)), 3.5 if 0 < k < 3 else .2), .9, 0))
    add(a, lambda k: (box(0, 54, 150, 7), .15, 1))
    add(a, lambda k: (box(-75 + [2, 12, 90, 150, 150][k] / 2, 54, [2, 12, 90, 150, 150][k], 7), 1, 0))
    add(a, lambda k: (line([(-22, 76), (-6, 88), (24, 66)], 4), 1 if k >= 3 else 0, 0))
    return a

def combat_mastery():
    swing = [-2.3, -1.1, .3, 1.7, -2.3]
    a = [lambda k: (circle(0, 0, 8), 1, 0)]
    def blade(k, lag=0, al=1.0):
        u = swing[k] - lag
        at = lambda d, w: (d * math.cos(u) - w * math.sin(u), d * math.sin(u) + w * math.cos(u))
        return even([at(16, 5), at(72, 4), at(88, 0), at(72, -4), at(16, -5)]), al, 0
    a.append(blade)
    for n in (1, 2):
        add(a, lambda k, n=n: blade(k, n * .28 * (0 < k < 4), (.4 - n * .14) if 0 < k < 4 else 0))
    add(a, lambda k: (seg((-12 * math.sin(swing[k]) + 15 * math.cos(swing[k]), 12 * math.cos(swing[k]) + 15 * math.sin(swing[k])),
                          (12 * math.sin(swing[k]) + 15 * math.cos(swing[k]), -12 * math.cos(swing[k]) + 15 * math.sin(swing[k])), 3), 1, 0))
    for r, al in ((88, .7), (70, .4)):                       # one clean arc
        add(a, lambda k, r=r, al=al: (sector(0, 0, r - 1.6, r, swing[0], max(swing[0] + .02, swing[k])), al if 0 < k < 4 else 0, 0))
    for i, u in enumerate((-1.7, -.4, .9)):                  # whatever comes is cut in two
        hit = k_at = i + 1
        for side in (-1, 1):
            def half(k, u=u, side=side, hit=k_at):
                gone = max(0, k - hit)
                x, y = 70 * math.cos(u), 70 * math.sin(u)
                px, py = -math.sin(u) * side * (6 + gone * 9), math.cos(u) * side * (6 + gone * 9)
                return poly(x + px, y + py + gone * 5, 7, 3, side * math.pi / 2 + gone), .9 if gone < 3 else .3, 0
            a.append(half)
    return a

SCENES = {"Super senses": super_senses, "Precognition": precognition, "Postcognition": postcognition, "Clairvoyance": clairvoyance,
          "Supernatural sensing": supernatural_sensing, "Finding": finding, "Truth sense": truth_sense, "Appraisal": appraisal,
          "Omnilingualism": omnilingualism, "Super intelligence": super_intelligence, "Perfect memory": perfect_memory,
          "Instant learning": instant_learning, "Combat mastery": combat_mastery}

build("Senses, Knowledge & Skill", "senses", COLORS[6], SCENES)
