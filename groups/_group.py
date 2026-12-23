"""Scenes for parent groups: finished member drawings, cut out of their cards and placed together."""
import io
import re
import runpy

import resvg_py
from PIL import Image

from _back import BACK
from _card import ROOT
from _plant import *



def pieces(slug):
    """Top-level elements of a finished card's drawing."""
    card = ROOT / f"out/{slug}.svg"
    if not card.exists():
        runpy.run_path(str(ROOT / f"groups/{slug}.py"))
    art = card.read_text(encoding="utf-8").split('clip-path="url(#panel)">', 1)[1]
    found, depth, start = [], 0, 0
    for tag in re.finditer(r"<(/?)\w+[^<>]*?(/?)>", art):
        if not depth and not tag[1]:
            start = tag.start()
        depth += 0 if tag[2] else -1 if tag[1] else 1
        if depth < 0:
            return found
        if not depth:
            found.append(art[start:tag.end()])


def member(slug, x, y, h, flip=False, only=None, rot=0):
    """A member standing at (x, y), `h` tall. `only` keeps just those pieces instead of dropping its BACK pieces."""
    n = f"m{x:.0f}-{y:.0f}-"
    art = "".join(p for i, p in enumerate(pieces(slug)) if (i in only if only else i not in BACK[slug]) or p.startswith(("<clipPath", "<defs")))
    art = re.sub(r'(id="|url\(#|href="#)', rf"\g<1>{n}", art)  # the same id may be used on two cards
    seen = resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 333" width="448" height="333">{art}</svg>')
    a, b, c, d = Image.open(io.BytesIO(bytes(seen))).getchannel("A").getbbox()
    s = h / (d - b)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s:.4f} {s:.4f}) translate({-(a + c) / 2} {-d})">{art}</g>'


GREY = "#ece9e3", "#dcd7cd", "#c2baab", "#a69e8d"
SAVANNA = "#f3ecd2", "#dccf9a", "#c9b26a", "#a98f4e"
FOREST = "#dcebd2", "#a9c79a", "#7a9a55", "#5c7c42"
DUSK = "#3b3f63", "#2f3352", "#272a45", "#20233a"
SNOW = "#d5e6f0", "#c0d8e6", "#f4f9fc", "#dbe9f2"


def field(y, sky="#d9ecf3", hill="#b5d3b0", top="#7faa55", base="#5f8a40"):
    """Open land with its horizon at `y`, so a back row of animals has ground to stand on."""
    return (f'<rect width="448" height="333" fill="{sky}"/><path d="M0 {y + 8} C90 {y - 22} 170 {y + 4} 250 {y} C320 {y - 4} 380 {y - 18} 448 {y - 4} V333 H0Z" fill="{hill}"/>'
            f'<path d="M0 262 C120 250 320 258 448 266 V333 H0Z" fill="{top}"/><path d="M0 306 C120 296 320 300 448 308 V333 H0Z" fill="{base}"/>')


def bough(d, w=15):
    """Branch along path `d`."""
    return line(d, w, "#6b4a30") + line(d, w * .3, "#8a6444")


def trunk_at(x, w, colour="#8a6a48"):
    """Tree trunk from top to bottom of the panel."""
    return f'<path d="M{x} -4 H{x + w} L{x + w + 8} 337 H{x - 8}Z" fill="{colour}"/><path d="M{x} -4 h{w * .3:.0f} l-6 341 H{x - 8}Z" fill="{mix(colour, "#ffffff", .2)}"/>'


def pool(y, colour="#6fb3c8", foam="#b5dfe9"):
    """Water in front, from `y` down."""
    return (f'<path d="M0 {y} C70 {y - 10} 130 {y + 8} 210 {y} C290 {y - 8} 360 {y + 8} 448 {y - 2} V333 H0Z" fill="{colour}"/>'
            + line(f"M24 {y + 18} h54 M300 {y + 16} h70 M150 {y + 30} h50", 4, foam))


def seabed(y=276):
    """Shallow sea; the sandy floor starts at height y."""
    return ('<rect width="448" height="333" fill="#6fb0cc"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#9fd0e0"/>'
            f'<path d="M0 {y} C110 {y - 14} 220 {y + 6} 320 {y - 6} C370 {y - 12} 420 {y - 6} 448 {y - 2} V333 H0Z" fill="#dcc79a"/><path d="M0 314 C120 304 320 308 448 316 V333 H0Z" fill="#c9b07c"/>')


def leafy():
    """Pale close-up background with big soft leaves in the corners, for small animals seen from above."""
    leaf = lambda x, y, r, s: f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0 0 C40 -46 120 -50 180 0 C120 50 40 46 0 0Z" fill="#cbe0b6"/><path d="M0 0 H170" stroke="#b7d19f" stroke-width="4"/></g>'
    return '<rect width="448" height="333" fill="#e6f0da"/>' + leaf(-30, 60, -28, 1) + leaf(300, 350, -40, 1.1) + leaf(470, 40, 160, .9) + leaf(-20, 300, 12, .9)


def lens():
    """Bright circle of a microscope, for scenes with single cells."""
    return ('<rect width="448" height="333" fill="#b9cfd8"/><ellipse cx="224" cy="166" rx="262" ry="196" fill="#cfe0e6"/><ellipse cx="224" cy="166" rx="226" ry="164" fill="#e4eff2"/>')
