"""Drawing tools for theropods. Only parts that really are alike (toes, claws, feathers, eyes) live here;
each group's body, head, proportions and pose are set in its own script."""
from _card import STONE, STONE_FAR, shaded, smooth, tube

INK, DARK, MARK, CREAM = "#2f2a1e", "#5f5747", "#776c57", "#d6cdb9"


def at(x, y, rot, art, sx=1, sy=None):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sx} {sx if sy is None else sy})">{art}</g>'


def line(d, width=2.4, colour=DARK):
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def claw(x, y, rot, length, w=3, fill=INK):
    return at(x, y, rot, f'<path d="M0 {-w} C{length * .5} {-w * 1.3} {length * .9} {-w * .2} {length} {w * 1.6} C{length * .6} {w * .7} {length * .3} {w} 0 {w}Z" fill="{fill}"/>')


def foot(x, y, rot=0, s=1.0, far=False):
    light, mid, dark = STONE_FAR if far else STONE
    toes = "".join(f'<path d="{tube((0, 0, 5), (a * .5, b * .7, 4.2), (a, b, 3.4))}" fill="{c}"/>{claw(a + 1, b, 12, 9, 2.8)}'
                   for a, b, c in ((-9, 5, dark), (28, 4, dark), (24, 7.5, mid), (13, 8.5, light)))
    return at(x, y, rot, toes, s)


def leg(name, hip, knee, ankle, toe, w, far=False, rot=0, s=None, marks=""):
    """Thigh, shin and long foot bones through the four joints, then three toes."""
    def mid(a, b, t=.45):
        return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    d = tube((*hip, w), (*mid(hip, knee), w * .88), (*knee, w * .5), (*mid(knee, ankle, .35), w * .42), (*ankle, w * .22 + 1), (*toe, w * .18 + 1.5))
    return foot(*toe, rot, s or w / 24 + .15, far) + shaded(name, d, *(STONE_FAR if far else STONE), marks)


def arm(name, shoulder, elbow, wrist, w, fingers=3, rot=30, reach=12, nail=10, spread=22, far=False):
    tones = STONE_FAR if far else STONE
    hand = "".join(at(*wrist, rot + (i - (fingers - 1) / 2) * spread,
                      f'<path d="{tube((0, 0, w * .4), (reach, 0, w * .26))}" fill="{tones[1]}"/>' + claw(reach, 0, 15, nail, w * .28 + .6))
                   for i in range(fingers))
    return hand + shaded(name, tube((*shoulder, w), (*elbow, w * .62), (*wrist, w * .42)), *tones)


def body(name, points, marks="", outline=None):
    """Tail to neck in one piece, with a pale underside. `outline` replaces the plain edge, e.g. with fuzz()."""
    belly = tube(*[(x, y + r * .95, r * .5) for x, y, r in points])
    return shaded(name, outline or tube(*points), *STONE, f'<path d="{belly}" fill="{CREAM}"/>{marks}')


def fuzz(points, h=5):
    """Like tube(), with an edge of short feathers swept toward the tail (the first point)."""
    s = smooth(points, 12)
    def edge(samples, side):
        out = []
        for i, (x, y, r, nx, ny) in enumerate(samples):
            grow = r + (h * .6 if i % 2 else 0)
            back = h if i % 2 else 0
            out.append(f"{x + side * nx * grow + ny * back:.1f} {y + side * ny * grow - nx * back:.1f}")
        return out
    return "M" + " L".join(edge(s, 1) + edge(s, -1)[::-1]) + "Z"


def bands(rows, fill=MARK, opacity=.85):
    """Back stripes (x, y of the back, height, width), narrowing downward."""
    return f'<g fill="{fill}" fill-opacity="{opacity}">' + "".join(
        f'<path d="M{x - w} {y - 8} C{x - w * .6:.1f} {y + h * .4:.1f} {x - w * 1.6:.1f} {y + h * .7:.1f} {x - w * 1.6:.1f} {y + h} C{x} {y + h * .7:.1f} {x + w * 1.1:.1f} {y + h * .4:.1f} {x + w} {y - 8}Z"/>'
        for x, y, h, w in rows) + "</g>"


def spots(rows, fill=MARK):
    return f'<g fill="{fill}">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8}"/>' for x, y, r in rows) + "</g>"


def feathers(x, y, start, stop, n, length, w=6, fills=(MARK, "#8c826c"), taper=0.0):
    """A fan of rounded feathers from one point; 0 degrees points right, 90 down."""
    out = ""
    for i in range(n):
        t = i / max(n - 1, 1)
        size = length * (1 - taper * t)
        out += at(x, y, round(start + (stop - start) * t, 1), f'<path d="M0 {-w * .3:.1f} L{size * .7:.1f} {-w * .6:.1f} Q{size:.1f} {-w * .5:.1f} {size:.1f} 0 Q{size:.1f} {w * .5:.1f} {size * .7:.1f} {w * .6:.1f} L0 {w * .3:.1f}Z" fill="{fills[i % len(fills)]}"/>')
    return out


def eye(x, y, r=4.8, brow=True):
    return (f'<circle cx="{x}" cy="{y}" r="{r + 1.6}" fill="{DARK}"/><circle cx="{x}" cy="{y}" r="{r}" fill="#ddd3bd"/><circle cx="{x + r * .2}" cy="{y}" r="{r * .58}" fill="{INK}"/>'
            f'<circle cx="{x + r * .42}" cy="{y - r * .3}" r="{r * .22}" fill="#fff"/>'
            + (line(f"M{x - r * 1.5} {y - r * .7} Q{x} {y - r * 2} {x + r * 1.5} {y - r * .5}", 2.6) if brow else ""))


def teeth(x0, y0, x1, y1, n, h=5):
    """Pointed teeth along a straight gum line; negative `h` points up."""
    dx, dy = (x1 - x0) / n, (y1 - y0) / n
    return '<g fill="#f4efe3">' + "".join(
        f'<path d="M{x0 + dx * i:.1f} {y0 + dy * i:.1f} L{x0 + dx * (i + .5):.1f} {y0 + dy * (i + .5) + h * (1.25 if i % 3 == 1 else .9):.1f} L{x0 + dx * (i + 1):.1f} {y0 + dy * (i + 1):.1f}Z"/>'
        for i in range(n)) + "</g>"
