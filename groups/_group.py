"""Scenes for parent groups: finished member drawings, cut out of their cards and placed together."""
import io
import re
import runpy

import resvg_py
from PIL import Image

from _card import ROOT, slugify  # noqa: F401
from _plant import *

# Pieces of each member's card that are backdrop or loose props, by position in its drawing.
BACK = {
    "accipitridae": (), "agaricomycetes": (0, 1), "alligatoridae": (0, 1, 2), "amoebozoa": (0, 1, *range(4, 27)), "anthophila": tuple(range(12)),
    "asteraceae": (0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17), "bacillota": tuple(range(8)), "caelifera": (0, 1, 2, 3), "carcharhiniformes": (0, 1, 2, 3, 4, 5, 6),
    "chasmosaurinae": (0, 1, 2), "ciliophora": (0, 1, 14, 15, 16, 17, 18), "coccinellidae": (0, 1, 2, 3, 4, 5), "corvidae": (2, 3, 4, 5), "crocodylidae": (0, 37, 38, *range(39, 46)),
    "cyanobacteriota": (0, 1, 2, 3, 4, 5, *range(56, 68)), "diplodocidae": (0, 1, 2), "elephantidae": (0, 1, 2), "formicidae": (0, 1, 2, 14), "gammaproteobacteria": (0,),
    "gavialidae": (0, 1, 2), "gorillini": (0, 1, 2), "herpestidae": (0, 1, 2, 5, 6, 7), "hominina": (0, 1, 2), "hyaenidae": (0, 1, 2),
    "hylidae": (0, 1, 2, 3, 4, 5, 6, 7, 8), "hylobatidae": (2, 3, 4, 5, 6), "orchidaceae": (0, 1, 2, 3, 4, 5, 6), "odonata": (0, 1, 2, 3, 4), "panina": (0, 1, 2, 5),
    "pantherinae": (0, 1, 2), "papilionidae": tuple(range(9)), "ponginae": (0, 1, 2, 3, 4), "rosaceae": (0, 1, 2, 3, 4, 5, 6), "spirochaetota": (0, 1, 2, 3, 4, 5, 6, 7),
    "stegosauria": (0, 1, 2), "testudinidae": (0, 1, 2, 3, 4, 5, 6, 7), "tyrannosaurinae": (0, 1, 2), "viverridae": (0, 1, 2, 5, 6, 7, 8, 9)}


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
