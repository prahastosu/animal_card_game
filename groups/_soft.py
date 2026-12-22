"""Drawing tools for soft and shelled animals: coiled shells, feathery arms, tentacle crowns, open water."""
from _bug import *

STONE_SEA = "#dedad2"  # colourless water, for extinct animals


def water(colour="#a9d8e4", dark=None):
    """Plain water filling the card, with a darker lower part if given."""
    return f'<rect width="448" height="333" fill="{colour}"/>' + (f'<path d="M0 210 C120 186 300 236 448 200 V333 H0Z" fill="{dark}"/>' if dark else "")


def crown(x, y, rx, n, h, colour, w=8, spread=.7, curl=12, tip=None):
    """Tentacles rising from a mouth rim `rx` wide and leaning outward; `tip` colours a bead on each end."""
    out = ""
    for i in range(n):
        f = 2 * i / (n - 1) - 1
        a, b = x + f * rx, y - 5 * (1 - f * f)
        c, d = a + f * h * spread, y - h * (1 - .5 * f * f)
        out += line(f"M{a:.1f} {b:.1f} C{a + f * 4:.1f} {b - h * .5:.1f} {c - curl * (1 if i % 2 else -1):.1f} {d + h * .3:.1f} {c:.1f} {d:.1f}", w, colour)
        if tip:
            out += f'<circle cx="{c:.1f}" cy="{d:.1f}" r="{w * .72:.1f}" fill="{tip}"/>'
    return out


def frond(points, barb, colour, w=4, step=3, lean=.5, sides=(1, -1), blunt=.25):
    """Curved stem through (x, y) points with side branches that shorten toward its tip (the last point)."""
    s = smooth([(x, y, 1) for x, y in points])
    n = len(s) - 1
    rows = " ".join(f"M{x:.1f} {y:.1f} l{(nx * k - ny * lean) * b:.1f} {(ny * k + nx * lean) * b:.1f}"
                    for i, (x, y, _, nx, ny) in enumerate(s) if i % step == 1 for k in sides for b in (barb * (blunt + (1 - blunt) * (1 - i / n)),))
    return line(rows, w * .62, colour) + line("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y, *_ in s), w, colour)


def coil(name, x, y, size, grow, turns, end, tones, ribs=0, ink=None, inside="", turn=1):
    """Coiled shell around (x, y), `size` from there to the outer lip. The lip sits at `end` degrees
    from the centre (90 is down) and opens clockwise; each whorl is `grow` times
    the one before; `ribs` is their number per whorl. turn=-1 mirrors that. Returns the shell and its lip (x, y, radius)."""
    half = (grow - 1) / (grow + 1)
    mid = size / (1 + half)

    def at_(back):  # `back` whorls before the lip
        a, r = radians(end - turn * back * 360), mid * grow ** -back
        return x + r * cos(a), y + r * sin(a), r * half, cos(a), sin(a)

    n = int(turns * 12)
    ink = ink or tones[2]
    seam = "M" + " L".join(f"{a - c * r:.1f} {b - d * r:.1f}" for a, b, r, c, d in (at_(i / 24) for i in range(int(turns * 24) - 12)))
    rib = " ".join(f"M{a - c * r:.1f} {b - d * r:.1f} Q{a + turn * d * r * .3:.1f} {b - turn * c * r * .3:.1f} {a + c * r:.1f} {b + d * r:.1f}"
                   for a, b, r, c, d in (at_(i / ribs + .02) for i in range(int(turns * ribs)))) if ribs else ""
    art = shaded(name, tube(*(at_(i / 12)[:3] for i in range(n, -1, -1))), *tones, (line(rib, max(size * .035, 2), ink) if ribs else "") + inside + line(seam, max(size * .03, 2), tones[2]))
    return art, at_(0)[:3]


def arm(x, y, heading, turns, length, width, fill, suckers, sucker="#ffd9bd"):
    """Walk along a path whose heading follows `turns`, a list of radians-per-unit bends, narrowing to the tip."""
    n, left, right, dots = 90, [], [], []
    step = length / n
    for i in range(n + 1):
        t = i / n
        w = width * (1 - t) ** .8 + 1.5
        nx, ny = -sin(heading), cos(heading)
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
        if suckers and i % 5 == 2 and w > 2.6:
            side = suckers * w * .55
            dots.append(f'<circle cx="{x + nx * side:.1f}" cy="{y + ny * side:.1f}" r="{w * .3:.1f}"/>')
        heading += turns[min(int(t * len(turns)), len(turns) - 1)] * step
        x, y = x + cos(heading) * step, y + sin(heading) * step
    outline = " ".join(f"{a:.1f},{b:.1f}" for a, b in left + right[::-1])
    return f'<polygon points="{outline}" fill="{fill}" stroke="{fill}" stroke-linejoin="round"/><g fill="{sucker}">{"".join(dots)}</g>'
