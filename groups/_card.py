"""Shared card frame. A group script only draws; this adds the frame and text and writes out/<slug>.svg and .png.

    python groups/iguanodontia.py   # one card
    python groups/_card.py          # every card, then how many groups still have no script
"""
import re
import runpy
import textwrap
from concurrent.futures import ProcessPoolExecutor
from html import escape
from math import hypot
from pathlib import Path

import resvg_py

ROOT = Path(__file__).resolve().parent.parent
FONTS = [str(p) for p in sorted((ROOT / "fonts").glob("*.ttf"))]
COLORS = {"Bacteria": "#e8590c", "Archaea": "#9c36b5", "Eukaryota": "#c99400", "Archaeplastida": "#2f9e44",
          "Fungi": "#a0522d", "Animalia": "#3b5bdb", "Vertebrata": "#1098ad", "Synapsida": "#d6336c",
          "Sauropsida": "#5c940d"}


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def load_tree():
    """Every group of tree.txt by slug. '>>X' continues under X; one space of indent is one level."""
    nodes, stack = {}, [None]
    for line in (ROOT / "tree.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        if line.startswith(">>"):
            stack = [nodes[line[2:].strip()]]
            continue
        depth = len(line) - len(line.lstrip(" "))
        raw, time, examples, flags = (line.strip().split("|") + [""] * 3)[:4]
        name, common = re.fullmatch(r"(.*?)(?:\s*\(([^()]*)\))?", raw).groups()
        key, parent = name.removeprefix("†"), stack[depth]
        node = nodes[key] = {
            "name": key, "common": common or "", "time": time, "examples": examples, "flags": flags,
            "extinct": raw.startswith("†") or bool(parent and parent["extinct"]),
            "color": COLORS.get(key) or (parent["color"] if parent else "#888888"),
            "path": parent["path"] + [parent] if parent else [], "leaf": True}
        if parent:
            parent["leaf"] = False
        stack[depth + 1:] = [node]
    return {slugify(n["name"]): n for n in nodes.values()}


def text(x, y, size, s, fill, weight=400, room=448, anchor="start"):
    size = min(size, room / (len(s) * 0.54))  # shrink long names to fit
    return (f'<text x="{x}" y="{y}" font-size="{size:.1f}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def card_svg(node, art):
    def cap(s):
        return s[:1].upper() + s[1:]

    c, parent = node["color"], (node["path"] or [node])[-1]
    status = "Common ancestor" if node is parent else "† Extinct" if node["extinct"] else "Living"
    when = " · ".join([node["time"] or ("Extinct" if node["extinct"] else "Living today")]
                      + [w for f, w in (("g", "grade"), ("d", "debated")) if f in node["flags"]])
    lines = textwrap.wrap("e.g. " + node["examples"] if node["leaf"] else cap(node["examples"]), 54) if node["examples"] else []
    assert len(lines) <= 3, f"examples too long: {node['name']}"
    crumbs = " › ".join((["…"] if len(node["path"]) > 3 else []) + [p["name"] for p in node["path"][-3:]])
    panel = "#f4f2f0" if node["extinct"] else c
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 700" width="500" height="700" font-family="Fira Sans">
<clipPath id="panel"><rect width="448" height="333" rx="16"/></clipPath>
<rect width="500" height="700" rx="26" fill="{c}"/>
<path d="M5 80H495V672a23 23 0 0 1-23 23H28a23 23 0 0 1-23-23Z" fill="#fff"/>
{text(26, 51, 20, cap(parent["common"] or parent["name"]), "#fff", 600, 340)}
{text(474, 51, 17, status, "#fff", 600, anchor="end")}
<rect x="26" y="100" width="448" height="333" rx="16" fill="{panel}" fill-opacity="{1 if node["extinct"] else .12}"/>
<g transform="translate(26 100)" clip-path="url(#panel)">{art}</g>
{text(26, 487, 34, node["name"], "#1a1a1a", 700)}
{text(26, 518, 20, cap(node["common"]), "#555") if node["common"] else ""}
<path d="M26 534H474" stroke="{c}" stroke-opacity=".5" stroke-width="2"/>
{text(26, 564, 17, when, c, 600)}
{"".join(text(26, 592 + 22 * i, 16, s, "#333") for i, s in enumerate(lines))}
{text(26, 675, 13, crumbs, "#777") if crumbs else ""}
</svg>'''


def smooth(points, steps=10):
    """Curve through (x, y, radius) points, as (x, y, radius, normal x, normal y) samples."""
    p, out = [points[0], *points, points[-1]], []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(steps):
            t = i / steps
            out.append([.5 * (2 * q + (r - o) * t + (2 * o - 5 * q + 4 * r - s) * t * t + (3 * q - o - 3 * r + s) * t ** 3)
                        for o, q, r, s in zip(a, b, c, d)])
    out.append(list(points[-1]))
    samples = []
    for i, (x, y, r) in enumerate(out):
        (x0, y0, _), (x1, y1, _) = out[max(i - 1, 0)], out[min(i + 1, len(out) - 1)]
        size = hypot(x1 - x0, y1 - y0) or 1
        samples.append((x, y, max(r, .3), (y1 - y0) / size, (x0 - x1) / size))
    return samples


def tube(*points):
    """Outline of a limb, neck or tail: a rounded tube through (x, y, radius) points."""
    s = smooth(points)
    up = " L".join(f"{x + nx * r:.1f} {y + ny * r:.1f}" for x, y, r, nx, ny in s)
    down = " L".join(f"{x - nx * r:.1f} {y - ny * r:.1f}" for x, y, r, nx, ny in reversed(s))
    a, b = s[-1][2], s[0][2]
    # Discs along the middle fill the pinholes left where a tight bend folds the outline over itself.
    discs = "".join(f" M{x - r:.1f} {y:.1f} a{r:.1f} {r:.1f} 0 1 1 {2 * r:.1f} 0 a{r:.1f} {r:.1f} 0 1 1 {-2 * r:.1f} 0Z" for x, y, r in ((x, y, r * .85) for x, y, r, _, _ in s[4:-4:4]) if r > 6)
    return f"M{up} A{a:.1f} {a:.1f} 0 0 1 {down} A{b:.1f} {b:.1f} 0 0 1 {s[0][0] + s[0][3] * b:.1f} {s[0][1] + s[0][4] * b:.1f}Z{discs}"


STONE = ("#c2b9a4", "#a39982", "#766d59")  # extinct animals: light, mid, dark
STONE_FAR = ("#857b67", "#70675a", "#554d40")  # their far-side limbs


def ground(top="#c2baab", base="#a69e8d", tuft="#b3aa99", tufts=((22, 30, -7), (36, 42, 4), (50, 26, 9), (398, 28, -8), (412, 42, 5), (426, 26, 8))):
    """Plain ground strip with a few grass tufts (x, height, bend). The default is colourless, for extinct animals."""
    grass = "".join(f'<path d="M{x} 306 q{b} {-h * .6:.0f} {b * 1.6:.0f} {-h} q{-b * .2:.1f} {h * .6:.0f} 8 {h}Z"/>' for x, h, b in tufts)
    return f'''<path d="M0 302 C90 292 180 296 260 293 C330 290 390 296 448 299 V333 H0Z" fill="{base}"/>
<path d="M0 302 C90 292 180 296 260 293 C330 290 390 296 448 299 V309 C390 305 330 300 260 303 C180 306 90 302 0 312Z" fill="{top}"/>
<g fill="{tuft}">{grass}</g>'''


def shaded(name, d, light, mid, dark, inside=""):
    """Path `d` lit from above: light top edge, dark underside, then `inside` (texture, markings) clipped to it."""
    return f'''<clipPath id="{name}"><path d="{d}"/></clipPath>
<clipPath id="{name}-lit"><path d="{d}" transform="translate(-4 -9)"/></clipPath>
<g clip-path="url(#{name})"><path d="{d}" fill="{dark}"/>
<g clip-path="url(#{name}-lit)"><path d="{d}" fill="{light}"/><path d="{d}" fill="{mid}" transform="translate(2 6)"/></g>
{inside}</g>'''


def save(script, art):
    """Write the card for the calling script. `art` is SVG markup on a 448 x 333 canvas."""
    slug = Path(script).stem
    svg = card_svg(load_tree()[slug], art)
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    (out / f"{slug}.svg").write_text(svg, encoding="utf-8")
    (out / f"{slug}.png").write_bytes(bytes(resvg_py.svg_to_bytes(
        svg_string=svg, zoom=2, font_files=FONTS, font_family="Fira Sans", skip_system_fonts=True)))


def draw(path):
    runpy.run_path(path)


if __name__ == "__main__":
    tree = load_tree()
    assert len(tree) == 888, len(tree)
    for n in tree.values():
        card_svg(n, "")  # every group's text must fit, drawn or not
    scripts = sorted(p for p in Path(__file__).parent.glob("*.py") if p.name[0] != "_")
    assert not (bad := [p.name for p in scripts if p.stem not in tree]), bad
    with ProcessPoolExecutor() as pool:
        for leaf in (True, False):  # parent groups reuse the finished drawings of their members
            list(pool.map(draw, [str(p) for p in scripts if tree[p.stem]["leaf"] == leaf]))  # list() so a failing card stops the run
    print(f"{len(scripts)} cards written to out/, {len(tree) - len(scripts)} groups still to draw")
