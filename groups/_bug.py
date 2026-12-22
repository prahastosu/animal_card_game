"""Drawing tools for arthropods: jointed legs, clear wings, compound eyes, ground seen from above.
Animals seen from above face up and are drawn as a right half (x > 0) for flip()."""
from _fish import *

SOIL = ("#cdb594", "#b89c78", "#e0ccb0")
SANDY = ("#ecd8a6", "#d6bc80", "#f7eac8")
DUST = ("#dedad2", "#c6bfb1", "#ece9e3")  # colourless, for extinct animals


def flip(art):
    return mirror(art, "-1 1")


def legs(rows, w, tones):
    """Jointed legs, each a row of (x, y) from the body to the toe, thinner after every joint."""
    out = ""
    for p in rows:
        n = len(p) - 1
        for i in reversed(range(n)):
            (a, b), (c, d) = p[i], p[i + 1]
            k = w * (1 - .62 * i / n)
            out += line(f"M{a:.1f} {b:.1f} L{c:.1f} {d:.1f}", round(k, 1), tones[2 if i and i == n - 1 else 1])
            if i:
                out += f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{k * .56:.1f}" fill="{tones[2]}"/>'
    return out


def oval(name, x, y, rx, ry, tones, inside="", rot=0):
    """Shaded ellipse; `inside` uses its own centre as 0, 0."""
    return at(x, y, rot, shaded(name, f"M{-rx} 0 A{rx} {ry} 0 0 1 {rx} 0 A{rx} {ry} 0 0 1 {-rx} 0Z", *tones, inside))


def facet(x, y, rx, ry, colour, rot=0):
    """Compound eye: one glossy bead."""
    return at(x, y, rot, f'<ellipse rx="{rx}" ry="{ry}" fill="{colour}"/><ellipse cx="{-rx * .25:.1f}" cy="{-ry * .4:.1f}" rx="{rx * .32:.1f}" ry="{ry * .24:.1f}" fill="#fff" fill-opacity=".75"/>')


def shine(d, w=5, opacity=.35):
    return f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity="{opacity}" stroke-width="{w}" stroke-linecap="round"/>'


def glass(d, veins="", fill="#ffffff", ink="#8fa3b5", opacity=.7, w=2.2):
    """See-through wing with veins."""
    return f'<path d="{d}" fill="{fill}" fill-opacity="{opacity}" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round"/>' + (line(veins, w * .75, ink) if veins else "")


def floor(tones=SOIL):
    """Ground seen from above."""
    base, mark, light = tones
    return (f'<rect width="448" height="333" fill="{base}"/><g fill="{mark}">' + "".join(f'<ellipse cx="{(i * 83) % 448}" cy="{(i * 57 + 12) % 333}" rx="{6 + i % 4 * 4}" ry="{3 + i % 3}"/>' for i in range(30))
            + f'</g><g fill="{light}">' + "".join(f'<circle cx="{(i * 61 + 30) % 448}" cy="{(i * 97 + 40) % 333}" r="{2 + i % 3}"/>' for i in range(18)) + "</g>")


def big_leaf(colour="#8fbf6a", vein="#74a650"):
    """One leaf blade filling the card, seen from above."""
    ribs = " ".join(f"M{x} {290 - x * .55:.0f} l{a} {b}" for x in range(30, 440, 70) for a, b in ((-30, -120), (90, 56)))
    return f'<rect width="448" height="333" fill="{colour}"/>' + line("M-10 300 L460 36", 9, vein) + line(ribs, 4, vein)
