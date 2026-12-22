"""Shared card frame. A group script only draws; this adds the frame and text and writes out/<slug>.svg and .png.

    python groups/iguanodontia.py   # one card
    python groups/_card.py          # every card, then how many groups still have no script
"""
import re
import runpy
import textwrap
from html import escape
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
    """End groups of tree.txt by slug. '>>X' continues under X; one space of indent is one level."""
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
    return {slugify(n["name"]): n for n in nodes.values() if n["leaf"]}


def text(x, y, size, s, fill, weight=400, room=448, anchor="start"):
    size = min(size, room / (len(s) * 0.54))  # shrink long names to fit
    return (f'<text x="{x}" y="{y}" font-size="{size:.1f}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def card_svg(node, art):
    def cap(s):
        return s[:1].upper() + s[1:]

    c, parent = node["color"], node["path"][-1]
    status = "† Extinct" if node["extinct"] else "Living"
    when = " · ".join([node["time"] or "Living today"]
                      + [w for f, w in (("g", "grade"), ("d", "debated")) if f in node["flags"]])
    lines = textwrap.wrap("e.g. " + node["examples"], 54) if node["examples"] else []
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
{text(26, 675, 13, crumbs, "#777")}
</svg>'''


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


if __name__ == "__main__":
    tree = load_tree()
    assert len(tree) == 619, len(tree)
    for n in tree.values():
        card_svg(n, "")  # every group's text must fit, drawn or not
    scripts = sorted(p for p in Path(__file__).parent.glob("*.py") if p.name != "_card.py")
    assert not (bad := [p.name for p in scripts if p.stem not in tree]), bad
    for p in scripts:
        runpy.run_path(str(p))
    print(f"{len(scripts)} cards written to out/, {len(tree) - len(scripts)} groups still to draw")
