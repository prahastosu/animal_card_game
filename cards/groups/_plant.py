"""Drawing tools for plants: leaves, petals, fruit, twigs and plain backdrops. Leaves and petals point up at rotation 0."""
from math import atan2

from _soft import *

LEAF, DEEP_LEAF, PALE_LEAF = "#5f9c45", "#3f7a3c", "#8fb85c"
SHAPES = {"oval": lambda t: sin(pi * t) ** .8, "egg": lambda t: sin(pi * t ** .6) ** .9, "spoon": lambda t: sin(pi * t ** 1.7) ** .9,
          "lance": lambda t: sin(pi * t ** .75) ** 1.3, "strap": lambda t: min(1, 5 * t + .3, (3.2 * (1 - t)) ** .7), "round": lambda t: (4 * t * (1 - t)) ** .5}


def close(back, light):
    """Plain backdrop with a paler disc, for a close-up of one part."""
    return f'<rect width="448" height="333" fill="{back}"/><circle cx="224" cy="166" r="150" fill="{light}"/>'


def outdoors(sky="#d9ecf3", hill="#b5d3b0", top="#7faa55", base="#5f8a40"):
    """Sky, one far hill and a strip of ground."""
    return (f'<rect width="448" height="333" fill="{sky}"/><path d="M0 236 C90 196 190 214 270 232 C340 208 400 212 448 224 V333 H0Z" fill="{hill}"/>'
            f'<path d="M0 290 C120 278 320 284 448 292 V333 H0Z" fill="{top}"/><path d="M0 306 C120 294 320 300 448 308 V333 H0Z" fill="{base}"/>')


def foliage(x, y, rot, length, width, colour=LEAF, kind="oval", veins=4, teeth=0, bend=0, rib=None):
    """Leaf growing from (x, y): one half in shade, pale midrib and side veins. `teeth` per side cut the edge, `bend` curves the tip."""
    n = teeth * 2 or 28
    f, rib = SHAPES[kind], rib or mix(colour, "#ffffff", .38)
    pts = [(bend * t * t, -length * t, width / 2 * f(t) * (1 if not teeth or i % 2 else .8)) for i in range(n + 1) for t in (i / n,)]
    side = lambda k: [f"{a + k * w:.1f} {b:.1f}" for a, b, w in pts]
    mid = [f"{a:.1f} {b:.1f}" for a, b, _ in pts]
    lines = "".join(f"M{bend * t * t:.1f} {-length * t:.1f} L{bend * t * t + k * width * .4 * f(t):.1f} {-length * t - width * .22:.1f} " for i in range(veins) for t in ((i + 1) / (veins + 1.6),) for k in (1, -1))
    return at(x, y, rot, f'<path d="M{" L".join(side(-1) + side(1)[::-1])}Z" fill="{colour}"/><path d="M{" L".join(mid + side(1)[::-1])}Z" fill="{mix(colour, "#10261a", .2)}"/>'
              + line(lines, max(width * .035, 1.4), rib) * bool(veins) + line("M" + " L".join(mid[:-2]), max(width * .06, 2), rib))


def heart(x, y, rot, s, colour=LEAF, veins=True):
    """Heart-shaped leaf about 100 units long, its stalk joining at (x, y)."""
    rib = mix(colour, "#ffffff", .38)
    return at(x, y, rot, f'<path d="M0 0 C-14 22 -54 18 -52 -20 C-50 -58 -14 -72 0 -100 C14 -72 50 -58 52 -20 C54 18 14 22 0 0Z" fill="{colour}"/><path d="M0 0 V-100 C14 -72 50 -58 52 -20 C54 18 14 22 0 0Z" fill="{mix(colour, "#10261a", .2)}"/>'
              + line("M0 0 V-88" + (" M0 -6 L-36 -4 M0 -6 L36 -4 M0 -24 L-34 -38 M0 -24 L34 -38 M0 -48 L-20 -62 M0 -48 L20 -62" if veins else ""), 3, rib), s)


PETAL = {"round": "M0 0 C{a} {b} {w} {c} {e} {d} C{f} {h} -{f} {h} -{e} {d} C-{w} {c} -{a} {b} 0 0Z", "point": "M0 0 C{w} {b} {w} {c} 0 {h} C-{w} {c} -{w} {b} 0 0Z"}


def petals(x, y, n, r, w, colour, rot=0, kind="round", squash=1, notch=0, edge=None, mark=""):
    """Ring of `n` petals of length `r` and half-width about `w`. `mark` is drawn on every petal; `notch` nicks the tips."""
    v = dict(a=f"{w * .5:.1f}", b=f"{-r * .2:.1f}", w=f"{w * 1.15:.1f}", c=f"{-r * .5:.1f}", e=f"{w * .8:.1f}", d=f"{-r * .85:.1f}", f=f"{w * .5:.1f}", h=f"{-r * 1.05:.1f}")
    d = PETAL[kind].format(**v)
    if notch:
        d = d.replace(f"C{v['f']} {v['h']} -{v['f']} {v['h']} -{v['e']} {v['d']}", f"C{w * .7:.1f} {-r * 1.02:.1f} {w * .3:.1f} {-r * 1.05:.1f} 0 {-r * (1 - notch):.1f} C{-w * .3:.1f} {-r * 1.05:.1f} {-w * .7:.1f} {-r * 1.02:.1f} {-w * .8:.1f} {-r * .85:.1f}")
    edge = edge or mix(colour, "#3a1430", .22)
    return at(x, y, 0, "".join(at(0, 0, rot + i * 360 / n, f'<path d="{d}" fill="{colour}" stroke="{edge}" stroke-width="2"/>{mark}') for i in range(n)), 1, squash)


def ball(name, x, y, r, tones, ry=None, rot=0, inside=""):
    """Round fruit with a highlight."""
    ry = ry or r
    return oval(name, x, y, r, ry, tones, inside, rot) + at(x, y, rot, shine(f"M{-r * .62:.1f} {-ry * .1:.1f} C{-r * .6:.1f} {-ry * .42:.1f} {-r * .4:.1f} {-ry * .62:.1f} {-r * .16:.1f} {-ry * .7:.1f}", max(r * .13, 2), .45))


def sprig(points, make, every=4, start=2, stop=None, lean=52, alternate=False):
    """Call make(x, y, rot, t) on both sides (or alternate sides) along a curve through (x, y) points; rot leans toward the tip."""
    s = smooth([(x, y, 1) for x, y in points])
    n, out = len(s), ""
    for j, i in enumerate(range(start, stop or n - 1, every)):
        (a, b, *_), (c, d, *_) = s[max(i - 1, 0)], s[min(i + 1, n - 1)]
        h = atan2(d - b, c - a) * 180 / pi + 90
        for k in ((1, -1)[j % 2],) if alternate else (1, -1):
            out += make(s[i][0], s[i][1], h + k * lean, i / n)
    return out


def stalk(points, w=6, colour="#5f8f3c"):
    """Smooth stem through (x, y) points."""
    return line("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y, *_ in smooth([(x, y, 1) for x, y in points])), w, colour)


def feather_leaf(points, size, w, colour=LEAF, every=2, lean=60, stem_w=5, stem=None, kind="lance"):
    """Fern or palm frond: a curved stem with leaflets that shorten toward the tip."""
    return (sprig(points, lambda x, y, r, t: foliage(x, y, r, size * (.35 + .65 * sin(pi * min(1, (t + .16) * .86)) ** .7), w, colour, kind, 0, rib=mix(colour, "#ffffff", .2)), every, 2, lean=lean)
            + stalk(points, stem_w, stem or mix(colour, "#3a2a10", .35)))
