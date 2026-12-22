"""Drawing tools for living birds, in colour: folded wings, beaks, legs with toes and water."""
from _bird import perch, plume, wing
from _mammal import *
from _theropod import feathers

INKS = ("#5c5a60", "#2f2d33", "#1b1a1f")
SNOW = fur("#f7f4ee", .5, .18)
ORANGE = fur("#e8892c")


def folded(name, x, y, rot, length, depth, tones, tips=None, n=5, rows=2, mark=""):
    """Folded wing from the shoulder at (x, y) back to the left; a negative `rot` lets the tip droop."""
    a, d = length, depth
    tips = tips or far(tones)
    quills = "".join(at(round(-a * .3 - i * a * .035, 1), round(-d * .12 + i * d * .11, 1), round(180 - i * 2.5, 1), f'<path d="M0 {-d * .13:.1f} L{a * (.52 - i * .055):.1f} {-d * .12:.1f} Q{a * (.7 - i * .055):.1f} 0 {a * (.5 - i * .055):.1f} {d * .13:.1f} L0 {d * .13:.1f}Z" fill="{tips[1 + i % 2]}"/>') for i in range(n))
    shape = f"M{-a * .02:.1f} {-d * .46:.1f} C{-a * .3:.1f} {-d * .62:.1f} {-a * .62:.1f} {-d * .36:.1f} {-a * .8:.1f} {-d * .02:.1f} C{-a * .62:.1f} {d * .34:.1f} {-a * .3:.1f} {d * .6:.1f} {-a * .02:.1f} {d * .46:.1f} C{d * .3:.1f} {d * .3:.1f} {d * .3:.1f} {-d * .3:.1f} {-a * .02:.1f} {-d * .46:.1f}Z"
    scallop = line(" ".join(f"M{-a * (.2 + r * .2):.1f} {d * (-.34 + k * .22 + r * .04):.1f} q{-a * .07:.1f} {d * .1:.1f} 0 {d * .2:.1f}" for r in range(rows) for k in range(3 - r // 2)), max(1.6, d * .045), tones[2])
    return at(x, y, rot, quills + shaded(name, shape, *tones, scallop + mark))


def shank(name, hip, ankle, toe, w, tones, skin, size=1.0, grip=False, rot=0):
    """Bird leg: feathered thigh down to the ankle, then a bare shin and toes; `grip` wraps them over a branch at toe y."""
    (hx, hy), (ax, ay), (x, y) = hip, ankle, toe
    b = w * .2 * size + 1.2
    toes = perch(x, y, b / 4 + .1, skin) if grip else at(x, y, rot, "".join(f'<path d="{tube((0, 0, b), (dx * .5 * b, dy * b * .5, b * .85), (dx * b, dy * b, b * .55))}" fill="{c}"/>' for dx, dy, c in ((-3.2, .7, mix(skin, "#1e120c", .3)), (6.4, .3, mix(skin, "#1e120c", .25)), (5.6, 1.5, skin), (3.6, 2.2, skin))))
    return (toes + line(f"M{ax} {ay} L{x} {y}", 2 * b, skin) + f'<circle cx="{ax}" cy="{ay}" r="{b * 1.25:.1f}" fill="{skin}"/>'
            + (shaded(name, tube((hx, hy, w), ((hx + ax) / 2, (hy + ay) / 2, w * .72), (hx + (ax - hx) * .86, hy + (ay - hy) * .86, w * .3)), *tones) if tones else ""))


def bill(name, x, y, rot, length, h, tones, hook=0.0, gape=0, low=None):
    """Beak rooted at (x, y). `hook` drops the tip, `gape` opens the lower half by that many degrees."""
    a, low = length, low or tones
    upper = f"M-3 {-h * .5:.1f} C{a * .4:.1f} {-h * .66:.1f} {a * .9:.1f} {-h * .42:.1f} {a} {h * (.06 + hook):.1f} C{a * .84:.1f} {h * .1:.1f} {a * .5:.1f} {h * .12:.1f} -3 {h * .1:.1f}Z"
    lower = f"M-3 {h * .02:.1f} C{a * .4:.1f} {h * .08:.1f} {a * .7:.1f} {h * .06:.1f} {a * .88:.1f} {h * .06:.1f} C{a * .7:.1f} {h * .3:.1f} {a * .3:.1f} {h * .5:.1f} -3 {h * .46:.1f}Z"
    mouth = f'<path d="M0 0 L{a * .7:.1f} 0 L{a * .68 * cos(radians(gape)):.1f} {a * .68 * sin(radians(gape)):.1f}Z" fill="#a8434a"/>' if gape else ""
    return at(x, y, rot, mouth + at(0, 0, gape, shaded(name + "l", lower, *far(low))) + shaded(name, upper, *tones))


def swell(y, fill, o=0, h=8):
    """Water filling the picture below a wavy edge at `y`; o=1 shifts the waves."""
    return f'<path d="M-20 {y} ' + " ".join(f"q28 {-h if (i + o) % 2 else h} 56 0" for i in range(9)) + f' V340 H-20Z" fill="{fill}"/>'


def moon(x, y, r=34):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fdf3d0"/><circle cx="{x - r * .3:.1f}" cy="{y - r * .2:.1f}" r="{r * .18:.1f}" fill="#ecdcab"/><circle cx="{x + r * .3:.1f}" cy="{y + r * .28:.1f}" r="{r * .24:.1f}" fill="#ecdcab"/>'


def bough(y0, y1, w=22):
    """Branch across the whole picture, rising or falling from y0 to y1."""
    m = (y0 + y1) / 2 + 8
    return shaded("bough", f"M-10 {y0} C120 {m} 300 {m} 458 {y1} V{y1 + w} C300 {m + w * 1.3:.0f} 120 {m + w * 1.3:.0f} -10 {y0 + w * 1.2:.0f}Z", "#a5814f", "#86643c", "#5f4526", line(f"M60 {y0 + w * .5:.0f} Q130 {m + 6} 200 {m + 8} M270 {m + 10} Q340 {m + 4} 400 {y1 + w * .5:.0f}", 3, "#6f4f31"))


def puff(points, tones, h=6, inside="", name="puff"):
    """Body with a soft edge of short feathers and a round front end."""
    x, y, r = points[-1]
    return shaded(name, fuzz(points, h) + f" M{x - r} {y} a{r} {r} 0 1 1 {2 * r} 0 a{r} {r} 0 1 1 {-2 * r} 0Z", *tones, inside)


def bones(joints):
    """Points along straight bones between (x, y, radius) joints, so tube() bends only at the joints."""
    out = [joints[0]]
    for a, b in zip(joints, joints[1:]):
        out += [tuple(p + (q - p) * t for p, q in zip(a, b)) for t in (.2, .5, .8)] + [b]
    return out
