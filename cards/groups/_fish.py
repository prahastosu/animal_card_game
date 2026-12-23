"""Drawing tools for fish: tails, fins, gills and underwater scenery. Bodies are trunk() points from tail to head."""
from math import pi

from _mammal import *


def caudal(name, x, y, rot, length, up, down, fork, tones, rays=3):
    """Tail fin pointing left from (x, y); `up` and `down` are the lobes, `fork` is how far the middle reaches (1 = straight edge)."""
    a, m = length, length * fork
    d = (f"M6 -6 C{-a * .25:.1f} {-up * .25:.1f} {-a * .65:.1f} {-up * .75:.1f} {-a} {-up} C{-a * .92:.1f} {-up * .5:.1f} {-m:.1f} {-up * .3:.1f} {-m:.1f} 0 "
         f"C{-m:.1f} {down * .3:.1f} {-a * .92:.1f} {down * .5:.1f} {-a} {down} C{-a * .65:.1f} {down * .75:.1f} {-a * .25:.1f} {down * .25:.1f} 6 6Z")
    fan = " ".join(f"M{-a * .14:.1f} {f * 8:.1f} L{-a * (fork + (1 - fork) * abs(f)) * .8:.1f} {f * (up if f < 0 else down) * .78:.1f}" for f in ((i - (rays - 1) / 2) / rays * 1.7 for i in range(rays)))
    return at(x, y, rot, shaded(name, d, *tones, line(fan, 2.4, tones[2]) if rays else ""))


def edge(name, points, start, stop, h, tones, side=1, lean=.5, rays=4, spiny=False):
    """Fin along the back (side=1) or belly (side=-1) between two samples of smooth(points); `h` may be a function of 0..1 from the tail."""
    s = smooth(points)[start:stop]
    n, root, rim, spokes = len(s) - 1, [], [], []
    for i, (x, y, r, nx, ny) in enumerate(s):
        t = i / n
        k = h(t) * min(1, 8 * t, 8 * (1 - t)) ** .5 if callable(h) else h * max(sin(pi * t), 0) ** .5  # both ends melt into the body
        if spiny and i % 2:
            k *= .72
        tip = x + nx * side * (r + k) + ny * lean * k, y + ny * side * (r + k) - nx * lean * k
        root.append(f"{x + nx * side * r * .6:.1f} {y + ny * side * r * .6:.1f}")
        rim.append(f"{tip[0]:.1f} {tip[1]:.1f}")
        if rays and i % rays == rays // 2:
            spokes.append(f"M{x + nx * side * r:.1f} {y + ny * side * r:.1f} L{x + nx * side * (r + k * .82) + ny * lean * k * .82:.1f} {y + ny * side * (r + k * .82) - nx * lean * k * .82:.1f}")
    return shaded(name, "M" + " L".join(root + rim[::-1]) + "Z", *tones, line(" ".join(spokes), 2.2, tones[2]) if spokes else "")


def fan(name, x, y, rot, length, w, tones, rays=4):
    """Soft fin on a narrow base at (x, y), spreading along `rot`."""
    a = length
    spokes = " ".join(f"M{a * .16:.1f} {f * w * .2:.1f} L{a * .82:.1f} {f * w * .72:.1f}" for f in ((i - (rays - 1) / 2) / rays for i in range(rays)))
    return at(x, y, rot, shaded(name, f"M-3 {-w * .2:.1f} C{a * .35:.1f} {-w * .55:.1f} {a * .75:.1f} {-w * .62:.1f} {a * .95:.1f} {-w * .4:.1f} C{a * 1.05:.1f} {-w * .1:.1f} {a:.1f} {w * .3:.1f} {a * .86:.1f} {w * .46:.1f} C{a * .55:.1f} {w * .5:.1f} {a * .2:.1f} {w * .36:.1f} -3 {w * .2:.1f}Z", *tones, line(spokes, 2.2, tones[2]) if rays else ""))


def blade(name, x, y, rot, base, h, sweep, tones, sy=1):
    """Stiff pointed shark fin standing on (x, y), its tip swept back by `sweep`; sy=-1 hangs it down."""
    b = base
    return at(x, y, rot, shaded(name, f"M{b * .55:.1f} 5 C{b * .2:.1f} {-h * .45:.1f} {-sweep * .5:.1f} {-h * .92:.1f} {-sweep} {-h} C{-sweep * .85:.1f} {-h * .55:.1f} {-b * .5:.1f} {-h * .25:.1f} {-b * .5:.1f} 5Z", *tones), 1, sy)


def gills(x, y, h, colour, n=1, gap=8, bend=7):
    return line(" ".join(f"M{x - i * gap} {y - h / 2} q{-bend} {h / 2} 0 {h}" for i in range(n)), 2.8, colour)


def mirror(art, axis="1 -1"):
    """An animal seen from above: the half that is drawn, and its reflection."""
    return f'<g id="half">{art}</g><use href="#half" transform="scale({axis})"/>'


def ripples(*spots_, colour="#ffffff"):
    return line(" ".join(f"M{x} {y} q16 -12 32 0 t32 0" for x, y in spots_), 4, colour)


def bed(top="#ead9a8", base="#d0b67c"):
    return ground(top, base, tufts=())


STONE_BED = {"top": "#c2baab", "base": "#a69e8d"}


def weed(x, h, colour="#6fa35c", base=302, w=8):
    n = max(int(h / 34), 2)
    return line(f"M{x} {base}" + " ".join(f" q{12 if i % 2 else -12} {-h / n / 2:.1f} 0 {-h / n:.1f}" for i in range(n)), w, colour)


def rock(name, x, y, s=1.0, tones=("#b3aaa4", "#8f8680", "#655d59")):
    return at(x, y, 0, shaded(name, "M-60 30 C-62 0 -40 -26 -8 -28 C26 -30 56 -10 60 30Z", *tones), s)


def coral(x, y, s, colour):
    return at(x, y, 0, line("M0 0 V-44 M0 -14 C-22 -18 -24 -32 -24 -50 M0 -22 C20 -26 24 -38 24 -56 M-24 -34 l-14 -14 M24 -40 l14 -12 M0 -40 l-8 -22 M0 -40 l9 -20", 11, colour), s)


def deep(colour="#1b2b4a", snow="#5f7aa8"):
    """Dark water far below the surface."""
    return f'<rect width="448" height="333" fill="{colour}"/><g fill="{snow}">' + "".join(f'<circle cx="{(i * 97) % 448}" cy="{(i * 61 + 17) % 333}" r="{1.4 + i % 3 * .6:.1f}"/>' for i in range(26)) + "</g>"
