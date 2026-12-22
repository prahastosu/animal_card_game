"""Drawing tools for sprawling and swimming animals. Every tool takes its colours, so living animals can be in colour;
the defaults are the colourless ones for extinct animals."""
from math import atan2, degrees

from _dinosaur import *
from _theropod import fuzz

GRASS = {"top": "#6f9c45", "base": "#7a5334", "tuft": "#5a8a38"}
SAND = {"top": "#e2c380", "base": "#c0935a", "tuft": "#a8ab5c"}
FOREST = {"top": "#a5814f", "base": "#6f4f31", "tuft": "#6d8f45"}


def trunk(name, points, tones=STONE, belly=CREAM, marks="", outline=None, low=.95, deep=.5):
    """Tail to neck in one piece with a pale underside; higher `low` or lower `deep` makes the pale part thinner."""
    under = f'<path d="{tube(*[(x, y + r * low, r * deep) for x, y, r in points])}" fill="{belly}"/>' if belly else ""
    return shaded(name, outline or tube(*points), *tones, under + marks)


def limb(name, joints, w, tones=STONE, toes=4, rot=20, reach=10, spread=22, nail=INK, nail_size=6, marks=""):
    """Leg through any number of joints, ending in spread toes that point along `rot`."""
    n = len(joints) - 1
    x, y = joints[-1]
    fan = "".join(at(x, y, rot + (i - (toes - 1) / 2) * spread, f'<path d="{tube((0, 0, w * .32), (reach, 0, w * .2 + .8))}" fill="{tones[2] if i % 2 else tones[1]}"/>'
                     + (claw(reach, 0, 8, nail_size, w * .14 + .9, nail) if nail else "")) for i in range(toes))
    return fan + shaded(name, tube(*[(*p, w * (1 - .6 * i / n)) for i, p in enumerate(joints)]), *tones, marks)


def rings(points, step=6, width=3, fill=MARK, start=0, stop=None, top=1.1, bottom=-1.1, opacity=1):
    """Bands across a body. `top` and `bottom` are how far they reach from the middle line, 1 being the edge."""
    s, out = smooth(points), ""
    for i in range(start, (stop or len(s)) - width, step):
        part = s[i:i + width + 1]
        edge = [f"{x + nx * r * top:.1f} {y + ny * r * top:.1f}" for x, y, r, nx, ny in part]
        edge += [f"{x + nx * r * bottom:.1f} {y + ny * r * bottom:.1f}" for x, y, r, nx, ny in reversed(part)]
        out += f'<path d="M{" L".join(edge)}Z"/>'
    return f'<g fill="{fill}" fill-opacity="{opacity}">{out}</g>'


def dots(points, step, r, fill, off=0.0, start=0, stop=None, stretch=1.0):
    """Row of spots along a body; `off` moves the row toward the back (1) or belly (-1)."""
    return f'<g fill="{fill}">' + "".join(
        f'<ellipse cx="{x + nx * w * off:.1f}" cy="{y + ny * w * off:.1f}" rx="{r * stretch:.1f}" ry="{r}" transform="rotate({degrees(atan2(nx, -ny)):.0f} {x + nx * w * off:.1f} {y + ny * w * off:.1f})"/>'
        for x, y, w, nx, ny in smooth(points)[start:stop:step]) + "</g>"


def stripe(points, off, width, fill):
    """Line running the length of a body at `off` from its middle."""
    return line("M" + " L".join(f"{x + nx * w * off:.1f} {y + ny * w * off:.1f}" for x, y, w, nx, ny in smooth(points)), width, fill)


def crest(points, length, w=4, fill=MARK, start=0, stop=None, step=3, lean=0):
    """Row of spines on the back; `length` is a number, or a function of 0..1 along the row."""
    row = back(points, start, stop, step)
    return "".join(at(x, y, a + lean, f'<path d="M-4 {-w} L{(length(i / max(len(row) - 1, 1)) if callable(length) else length):.1f} 0 L-4 {w}Z" fill="{fill}"/>') for i, (x, y, a) in enumerate(row))


def look(x, y, r=5.5, iris="#e0b23c", rim="#3b2f1c", slit=False, brow=""):
    """Eye in colour, with a round or upright-slit pupil."""
    pupil = f'<ellipse cx="{x + r * .15:.1f}" cy="{y}" rx="{r * (.22 if slit else .55):.1f}" ry="{r * (.86 if slit else .55):.1f}" fill="#17130d"/>'
    return (f'<circle cx="{x}" cy="{y}" r="{r + 1.5}" fill="{rim}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{iris}"/>{pupil}<circle cx="{x + r * .4:.1f}" cy="{y - r * .35:.1f}" r="{r * .22:.1f}" fill="#fff"/>'
            + (line(f"M{x - r * 1.5:.1f} {y - r * .7:.1f} Q{x} {y - r * 2:.1f} {x + r * 1.5:.1f} {y - r * .5:.1f}", 2.6, brow) if brow else ""))


def branch(light="#a5814f", dark="#6f4f31"):
    d = "M0 262 C90 246 190 248 262 240 C330 232 390 214 448 196"
    return f'<path d="{d} V216 C390 236 330 254 262 262 C190 270 90 270 0 286Z" fill="{dark}"/><path d="{d} V204 C390 223 330 241 262 249 C190 257 90 256 0 272Z" fill="{light}"/>'


def leaf(x, y, rot, s=1.0, fill="#6f9c45", vein="#4d7a2c"):
    return at(x, y, rot, f'<path d="M0 0 C14 -16 38 -16 52 0 C38 16 14 16 0 0Z" fill="{fill}"/><path d="M0 0 H44" stroke="{vein}" stroke-width="2"/>', s)


def sea(top=34, fill="#dedad2", foam="#f9f8f5"):
    """Underwater view with the surface at `top`."""
    swell = f"M0 {top} Q28 {top - 10} 56 {top}" + "".join(f" T{x} {top}" for x in range(112, 449, 56))
    return f'<path d="{swell} V333 H0Z" fill="{fill}"/><path d="{swell}" fill="none" stroke="{foam}" stroke-width="5"/>'


def bubbles(x, y, foam="#f9f8f5"):
    return f'<g fill="none" stroke="{foam}" stroke-width="3"><circle cx="{x}" cy="{y}" r="6"/><circle cx="{x + 13}" cy="{y - 15}" r="4"/><circle cx="{x - 8}" cy="{y + 15}" r="3"/></g>'


def fish(name, x, y, rot, s=1.0, tones=("#d9d4ca", "#b7ad9b", "#8c826c")):
    d = "M30 0 C14 -14 -14 -14 -28 0 L-42 -11 C-38 -4 -38 4 -42 11 L-28 0 C-14 14 14 14 30 0Z"
    return at(x, y, rot, shaded(name, d, *tones) + '<circle cx="20" cy="-2" r="2.200" fill="#2f2a1e"/>', s)


def forked(x, y, rot=0, colour="#2b2326", s=1.0):
    return at(x, y, rot, line("M0 0 H18 M18 0 C24 -2 28 -5 32 -9 M18 0 C24 2 28 5 32 9", 2.6, colour), s)


def flipper(name, x, y, rot, s=1.0, tones=STONE):
    """Paddle limb of a swimming reptile, pointing along `rot`."""
    return at(x, y, rot, shaded(name, "M-12 -12 C10 -14 40 -10 66 8 C74 16 66 22 54 20 C28 20 2 18 -12 12Z", *tones, line("M4 2 C24 2 44 8 58 14 M4 8 C20 10 34 14 46 17", 2, tones[2])), s)


def sail(points, height, start=0, stop=None, tones=STONE, spar=MARK, step=3, cross=False):
    """Fan of skin held up by long spines; `height` is a function of 0..1 along it, `cross` adds short crossbars."""
    from math import cos, radians, sin
    row = back(points, start, stop, 1)
    tips, n = [], len(row) - 1
    for i, (x, y, _) in enumerate(row):
        h, a = height(i / n), -112 + 44 * i / n  # fan evenly: following the back would cross the spines at the neck
        tips.append((x + h * cos(radians(a)), y + h * sin(radians(a)), x, y, h, a))
    d = "M" + " L".join(f"{t[2]:.1f} {t[3] + 6:.1f}" for t in tips) + " L" + " L".join(f"{t[0]:.1f} {t[1]:.1f}" for t in reversed(tips)) + "Z"
    ribs = line(" ".join(f"M{t[2]:.1f} {t[3]:.1f} L{t[0]:.1f} {t[1]:.1f}" for t in tips[1:-1:step]), 3, spar)
    if cross:
        ribs += "".join(at(round(t[2], 1), round(t[3], 1), round(t[5], 1), line(" ".join(f"M{t[4] * k:.1f} -5 V5" for k in (.3, .52, .74)), 3.5, spar)) for t in tips[1:-1:step] if t[4] > 30)
    return shaded("sail", d, *tones, ribs)


def scutes(points, start, stop, step=3, h=7, w=6, fill=MARK):
    """Low pointed armour plates along the back."""
    return "".join(at(x, y, a, f'<path d="M-4 {-w} C2 {-w} {h} -3 {h} 0 C{h} 2 2 {w} -4 {w}Z" fill="{fill}"/>') for x, y, a in back(points, start, stop, step))


def fangs(spots_, fill="#f6f3ea", w=3):
    """Separate teeth given as (x, y, length); a negative length points up."""
    return "".join(f'<path d="M{x - w} {y - (2 if n > 0 else -2)} L{x + w} {y - (2 if n > 0 else -2)} L{x + .5} {y + n}Z" fill="{fill}"/>' for x, y, n in spots_)
