"""Drawing tools for microbes and moulds: walled cells, DNA loops, whips, cilia, nuclei."""
from _plant import *


def germ(colour):
    """Inside, wall and outer line of a cell from one colour."""
    return mix(colour, "#ffffff", .42), colour, mix(colour, "#3a0a2a", .42)


def grains(x, y, rx, ry, n, r, fill):
    """`n` dots spread evenly over an ellipse, the same every run."""
    return spots([(x + rx * (i / n) ** .5 * cos(i * 2.4), y + ry * (i / n) ** .5 * sin(i * 2.4), r) for i in range(1, n + 1)], fill)


def dna(x, y, s=1.0, rot=0, colour="#5a2a8f"):
    """Loose loop of DNA, about 80 units long at scale 1."""
    return at(x, y, rot, line("M-38 2 C-30 -20 -22 6 -14 -10 C-6 -24 0 0 8 -12 C18 -24 24 -4 36 -8 C44 4 26 4 22 12 C14 22 8 4 -2 14 C-12 24 -16 8 -26 14 C-36 18 -42 12 -38 2Z", 4, colour), s)


def rod(points, colour, loop=0, dots=0, dot_r=2.4, inside=""):
    """Bacterium along (x, y, r) points, drawn as three nested layers; `loop` is the DNA scale at the middle, `dots` the grains per point."""
    a, b, c = germ(colour)
    s = smooth(points)
    x, y, r, nx, ny = s[len(s) // 2]
    tilt = atan2(-nx, ny) * 180 / pi
    shrink = lambda k: tube(*((px, py, pr * k) for px, py, pr in points))
    return (f'<path d="{shrink(1)}" fill="{c}"/><path d="{shrink(.86)}" fill="{b}"/><path d="{shrink(.74)}" fill="{a}"/>' + inside
            + (spots([(px + mx * pr * .5 * sin(i * 2.7 + j * 2), py + my * pr * .5 * sin(i * 2.7 + j * 2), dot_r) for i, (px, py, pr, mx, my) in enumerate(s[2:-2]) for j in range(dots) if (i + j) % 2], c) if dots else "")
            + (dna(x, y, loop, tilt) if loop else ""))


def ball_germ(x, y, r, colour, loop=0, dots=0, ry=None):
    """Round cell in the same three layers."""
    ry = ry or r
    a, b, c = germ(colour)
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry}" fill="{c}"/><ellipse cx="{x}" cy="{y}" rx="{r * .88:.1f}" ry="{ry * .88:.1f}" fill="{b}"/><ellipse cx="{x}" cy="{y}" rx="{r * .77:.1f}" ry="{ry * .77:.1f}" fill="{a}"/>'
            + (grains(x, y, r * .66, ry * .66, dots, 2.4, c) if dots else "") + (dna(x, y, loop) if loop else ""))


def skin(d, colour, w=7, inside=""):
    """Cell of any outline."""
    a, b, c = germ(colour)
    return f'<path d="{d}" fill="{a}" stroke="{c}" stroke-width="{w * 2}" stroke-linejoin="round"/><path d="{d}" fill="{a}" stroke="{b}" stroke-width="{w}" stroke-linejoin="round"/>' + inside


def whip(x, y, angle, length, colour, amp=7, period=34, w=4):
    """Wavy flagellum leaving (x, y) toward `angle` degrees."""
    return at(x, y, angle, line("M" + " L".join(f"{d} {amp * min(1, d / 25) * sin(2 * pi * d / period):.1f}" for d in range(0, length, 3)), w, colour))


def nucleus(x, y, r, colour="#7a4fa8"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{mix(colour, "#ffffff", .3)}" stroke="{colour}" stroke-width="{max(r * .16, 2.4):.1f}"/><circle cx="{x}" cy="{y}" r="{r * .4:.1f}" fill="{colour}"/>'


def lobes(x, y, r, n, depth, ry=1.0, phase=0):
    """Wobbly round outline with `n` lobes, as a path."""
    pts = [(x + r * (1 + depth * sin(n * a + phase)) * cos(a), y + r * ry * (1 + depth * sin(n * a + phase)) * sin(a)) for a in (2 * pi * i / 72 for i in range(72))]
    return "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z"


def lens(x, y, r, name, inside, fill="#eef4f6"):
    """Magnified view: a ringed circle whose contents are clipped to it."""
    return f'<clipPath id="{name}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><circle cx="{x}" cy="{y}" r="{r + 7}" fill="#ffffff"/><circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/><g clip-path="url(#{name})">{inside}</g>'
