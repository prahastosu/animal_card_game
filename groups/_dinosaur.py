"""Drawing tools for four-legged dinosaurs, on top of the general ones in _theropod.py."""
from _card import STONE, STONE_FAR, ground, save, shaded, smooth, tube
from _theropod import CREAM, DARK, INK, MARK, arm, at, bands, body, claw, eye, feathers, foot, leg, line, spots, teeth

HORN = ("#ddd5c4", "#c2b8a3", "#968b75")  # horn, bone and spikes


def column(name, hip, knee, sole, w, far=False, nails=3, marks=""):
    """Pillar leg: thick at the hip, slight knee, round flat foot with nails. `sole` is where it meets the ground."""
    (hx, hy), (kx, ky), (x, y) = hip, knee, (sole[0], sole[1] + 5)
    f = w * .52
    leg_shape = tube((hx, hy, w), ((hx + kx) / 2, (hy + ky) / 2, w * .86), (kx, ky, w * .6), ((kx + x) / 2, (ky + y) / 2, w * .46), (x, y - f, f))
    toes = "".join(f'<path d="M{x + f * (i * .62 - .2) - w * .15:.1f} {y} a{w * .15:.1f} {w * .24:.1f} 0 0 1 {w * .3:.1f} 0Z" fill="{INK}"/>' for i in range(nails))
    return shaded(name, leg_shape + f" M{x - f:.1f} {y - f:.1f} h{2 * f:.1f} v{f:.1f} h{-2 * f:.1f}Z", *(STONE_FAR if far else STONE), marks) + toes


def back(points, start=0, stop=None, step=4):
    """Points along the top edge of a body, with the outward angle in degrees, for plates, spikes and studs."""
    from math import atan2, degrees
    return [(round(x + nx * r, 1), round(y + ny * r, 1), round(degrees(atan2(ny, nx)), 1)) for x, y, r, nx, ny in smooth(points)[start:stop:step]]


def spike(x, y, rot, length, w=5, tones=HORN):
    """Straight cone pointing along `rot` (0 is right, -90 is up)."""
    return at(x, y, rot, f'<path d="M-3 {-w} L{length} 0 L-3 {w}Z" fill="{tones[1]}"/><path d="M-3 {w * .2:.1f} L{length} 0 L-3 {w}Z" fill="{tones[2]}"/>')


def horn(name, x, y, rot, length, w, bend=0, far=False):
    """Horn growing out of a skin mound at (x, y). `bend` curves the tip (negative is up when rot is 0)."""
    tones, skin = (("#a79d88", "#968b75", "#776d5b"), STONE_FAR) if far else (HORN, STONE)
    d = tube((w * .3, 0, w * .9), (length * .3, bend * .1, w * .8), (length * .65, bend * .45, w * .5), (length, bend, .6))
    rings = line("".join(f"M{length * t:.1f} {bend * t * t - w:.1f} q{w * .5:.1f} {w:.1f} 0 {2 * w:.1f} " for t in (.24, .36, .48)), 1.6, tones[2])
    mound = f"M{-w * 2.4:.1f} {w * 1.2:.1f} C{-w * 1.8:.1f} {-w * 1.1:.1f} {-w * .8:.1f} {-w * 1.5:.1f} {w * .5:.1f} {-w * 1.35:.1f} Q{w * 1.5:.1f} 0 {w * .5:.1f} {w * 1.35:.1f} C{-w * .6:.1f} {w * 1.9:.1f} {-w * 1.8:.1f} {w * 1.9:.1f} {-w * 2.4:.1f} {w * 1.2:.1f}Z"
    return at(x, y, rot, shaded(name, d, *tones, rings) + f'<path d="{mound}" fill="{skin[1]}"/>' + line(f"M{w * .5:.1f} {-w * 1.35:.1f} Q{w * 1.5:.1f} 0 {w * .5:.1f} {w * 1.35:.1f}", 2, skin[2]))
