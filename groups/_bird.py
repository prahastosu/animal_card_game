"""Drawing tools for birds: spread wings, folded wings, feathered tails and perching feet."""
from _card import STONE, STONE_FAR, ground, save, shaded, smooth, tube
from _theropod import CREAM, DARK, INK, MARK, at, body, claw, eye, feathers, fuzz, line, spots, teeth

FAR_FEATHERS = ("#665d4b", "#70675a")


def plume(x, y, rot, length, w, fill):
    return at(round(x, 1), round(y, 1), round(rot, 1), f'<path d="M0 {-w * .35:.1f} L{length * .75:.1f} {-w * .5:.1f} Q{length:.1f} {-w * .45:.1f} {length:.1f} 0 Q{length:.1f} {w * .45:.1f} {length * .75:.1f} {w * .5:.1f} L0 {w * .35:.1f}Z" fill="{fill}"/>')


def wing(name, bones, angles, lengths, n=16, w=11, fills=(MARK, "#8c826c"), covert=("#a39982", "#b3a992"), tones=STONE):
    """Spread wing. `bones` is shoulder to tip as (x, y, radius); feather angle and length run from shoulder to tip."""
    s = smooth(bones)
    def row(k, colours, count):
        out = ""
        for i in range(count):
            t = i / (count - 1)
            x, y = s[round(t * (len(s) - 1))][:2]
            out += plume(x, y, angles[0] + (angles[1] - angles[0]) * t ** 1.6, (lengths[0] + (lengths[1] - lengths[0]) * t) * k, w, colours[i % 2])
        return out
    return row(1, fills, n) + row(.5, covert, n) + shaded(name, tube(*bones), *tones)


def frond(points, side, tip, n=11, w=9, fills=(MARK, "#8c826c")):
    """Long bony tail with feathers on both sides. `points` runs from the body to the tail tip."""
    from math import atan2, degrees
    s, out = smooth(points), ""
    for i in range(n):
        k = round(i / (n - 1) * (len(s) - 1))
        x, y, _, nx, ny = s[k]
        along = degrees(atan2(nx, -ny))
        for d in (-1, 1):
            out += plume(x, y, along + d * (46 - 30 * i / n), side + (tip - side) * i / n, w, fills[(i + (d > 0)) % 2])
    return out


def perch(x, y, s=1.0, tone=DARK):
    """Toes wrapped over a branch whose top is at y."""
    return at(x, y, 0, "".join(f'<path d="M{dx} -5 q9 -1 9 9 q0 5 -3 8 q-5 -2 -6 -9Z" fill="{tone}"/>' for dx in (-10, -2, 6)), s)
