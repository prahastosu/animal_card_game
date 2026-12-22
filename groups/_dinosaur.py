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
