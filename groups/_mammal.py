"""Drawing tools for mammals: fur colours from one hex, paws, hooves, hands, ears and noses."""
from _reptile import *

MEADOW = GRASS
SAVANNA = {"top": "#c9a04e", "base": "#8a6238", "tuft": "#b98a3e"}
PINK = "#e79aa0"


def mix(a, b, t):
    """Colour `t` of the way from hex `a` to hex `b`."""
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t):02x}" for i in (1, 3, 5))


def fur(mid, light=.28, dark=.32):
    """Light, mid and dark tones from one colour."""
    return mix(mid, "#fff6e8", light), mid, mix(mid, "#1e120c", dark)


def far(tones):
    """The same tones in shadow, for the far-side limbs."""
    return tuple(mix(t, "#1e120c", .3) for t in tones)


FOSSIL = STONE  # extinct animals stay colourless


def paw(name, joints, w, tones=STONE, marks="", end=None, size=1.0, claws=None, flip=1):
    """Leg ending in a rounded paw. `end` colours the paw, `claws` adds claws, flip=-1 points the paw left."""
    x, y = joints[-1]
    n, a, b, h = len(joints) - 1, w * .5 * size, w * 1.15 * size, w * .72 * size
    e = end or tones
    d = f"M{-a:.1f} 0 C{-a * 1.2:.1f} {-h * .9:.1f} {b * .3:.1f} {-h * 1.25:.1f} {b * .8:.1f} {-h * .8:.1f} C{b * 1.15:.1f} {-h * .55:.1f} {b * 1.15:.1f} 0 {b * .9:.1f} 0Z"
    toes = line(f"M{b * .38:.1f} -1 q-1 {-h * .3:.1f} 0 {-h * .42:.1f} M{b * .7:.1f} -1 q-1 {-h * .26:.1f} 0 {-h * .36:.1f}", 1.8, mix(e[2], "#1e120c", .25))
    nails = "".join(claw(b * t, -h * .22, 24, 5 + w * .3, w * .1 + .8, claws) for t in (.42, .7, .95)) if claws else ""
    return (shaded(name, tube(*[(*p, w * (1 - .52 * i / n)) for i, p in enumerate(joints)]), *tones, marks)
            + at(x, y + w * .42, 0, shaded(name + "p", d, *e) + toes + nails, flip, 1))


def hoof(name, joints, w, tones=STONE, marks="", colour="#3a2f28", size=1.0):
    """Slim leg ending in a split hoof."""
    x, y = joints[-1]
    n, f = len(joints) - 1, w * .42 * size
    return (f'<path d="M{x - f * .9:.1f} {y - f * .4:.1f} L{x + f * .9:.1f} {y - f * .4:.1f} L{x + f * 1.5:.1f} {y + f * 1.5:.1f} H{x - f * 1.1:.1f}Z" fill="{colour}"/>' + line(f"M{x + f * .3:.1f} {y + f * .2:.1f} l{f * .3:.1f} {f * 1.2:.1f}", 1.4, mix(colour, "#ffffff", .3))
            + shaded(name, tube(*[(*p, w * (1 - .66 * min(1, i / max(n - 1, 1)))) for i, p in enumerate(joints)]), *tones, marks))


def ear(name, x, y, rot, w, h, tones=STONE, inner="#8c826c", tip=.0):
    """Ear standing on (x, y). tip=0 is round, tip=1 is pointed."""
    k = 1 - tip
    d = f"M{-w} 4 C{-w * 1.25:.1f} {-h * .5:.1f} {-w * (.9 * k + .15):.1f} {-h} 0 {-h} C{w * (.9 * k + .15):.1f} {-h} {w * 1.25:.1f} {-h * .5:.1f} {w} 4Z"
    return at(x, y, rot, shaded(name, d, *tones) + (at(w * .08, -h * .06, 0, f'<path d="{d}" fill="{inner}"/>', .62, .72) if inner else ""))


def nose(x, y, w=6, colour="#2f2a1e"):
    return f'<path d="M{x - w} {y - w * .5:.1f} Q{x} {y - w:.1f} {x + w} {y - w * .4:.1f} Q{x + w * .9:.1f} {y + w * .6:.1f} {x} {y + w * .8:.1f} Q{x - w * .8:.1f} {y + w * .4:.1f} {x - w} {y - w * .5:.1f}Z" fill="{colour}"/><ellipse cx="{x + w * .2:.1f}" cy="{y - w * .35:.1f}" rx="{w * .35:.1f}" ry="{w * .16:.1f}" fill="#fff" fill-opacity=".5"/>'


def whiskers(x, y, length=24, colour="#fff6e8", back=False):
    s = -1 if back else 1
    return line(f"M{x} {y} l{s * length} {-length * .12:.1f} M{x - 1} {y + 3} l{s * length} {length * .14:.1f} M{x - 2} {y + 6} l{s * length * .85:.1f} {length * .4:.1f}", 1.4, colour)


def tailed(name, points, tones=STONE, marks=""):
    return shaded(name, tube(*points), *tones, marks)


def hand(x, y, rot, s=1.0, tones=STONE, fingers=4, curl=0):
    """Hand with long fingers along `rot`; `curl` bends them as if gripping."""
    out = "".join(f'<path d="{tube((0, (i - (fingers - 1) / 2) * 4.4, 3.4), (12, (i - (fingers - 1) / 2) * 5.2, 3), (20, (i - (fingers - 1) / 2) * 5.4 + curl, 2.4))}" fill="{tones[1 + i % 2]}"/>' for i in range(fingers))
    return at(x, y, rot, out + f'<path d="{tube((2, -8, 3.4), (8, -14, 2.8), (13, -15, 2.4))}" fill="{tones[2]}"/><ellipse rx="9" ry="10" fill="{tones[1]}"/>', s)
