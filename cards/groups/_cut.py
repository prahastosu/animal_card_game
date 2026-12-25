"""Cutting animals out of their cards for the games: recolouring, and a cropped picture without the backdrop."""
import colorsys
import io
import re

import resvg_py
from PIL import Image, ImageDraw

SIDE = 512


def key_of(name):
    return re.sub(r"\W+", "-", name.lower().replace("'", "").replace("é", "e"))


def tint(hue, sat=1, light=0, when=lambda h, s, l: s > .15):
    """Recolour rule: colours that match `when` move to `hue` (None keeps it), with saturation multiplied and lightness shifted."""
    return lambda h, s, l: (h if hue is None else hue, min(1, s * sat), min(1, max(0, l + light))) if when(h, s, l) else (h, s, l)


def biggest(im):
    """Keep only the largest connected shape."""
    mask = im.getchannel("A").point(lambda a: 255 if a > 40 else 0)
    best, n = 0, 0
    while box := mask.point(lambda v: 255 if v == 255 else 0).getbbox():
        n += 1
        row = mask.crop((box[0], box[1], box[2], box[1] + 1)).tobytes()
        ImageDraw.floodfill(mask, (box[0] + row.index(255), box[1]), n)
        count = mask.histogram()[n]
        if count > best:
            best, keep = count, n
    im.paste((0, 0, 0, 0), mask=mask.point(lambda v: 0 if v == keep else 255))
    return im


def recolour(art, rule):
    def swap(m):
        h, l, s = colorsys.rgb_to_hls(*(int(m[1][i:i + 2], 16) / 255 for i in (0, 2, 4)))
        h, s, l = rule(h * 360, s, l)
        return "#" + "".join(f"{round(v * 255):02x}" for v in colorsys.hls_to_rgb(h / 360, l, s))
    return re.sub(r"#([0-9a-fA-F]{6})\b", swap, art)


def picture(art, name, turn=0, alone=False):
    """`art` cropped to what it shows, levelled by `turn` degrees; `alone` keeps only the biggest separate shape."""
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-226 -167 900 667" width="1800" height="1334">{art}</svg>'
    # the view is wider than the card, so parts beyond its edge are not cut off
    im = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert("RGBA")
    if alone:
        im = biggest(im)
    box = im.getchannel("A").getbbox()
    assert box[0] > 0 and box[1] > 0 and box[2] < im.width and box[3] < im.height, f"{name} is cut off"
    im = im.crop(box).rotate(-turn, Image.BICUBIC, expand=True)
    im = im.crop(im.getchannel("A").getbbox())
    im.thumbnail((SIDE, SIDE), Image.LANCZOS)
    return im
