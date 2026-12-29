"""Line-mandala logos for every category and power in ../superpowers.md.

Categories: one eighth, repeated by the 8 symmetries of the square (x=0, y=0, y=x, y=-x).
Powers: one half (u>=0), mirrored on u=0, then turned 45 degrees, so the mirror line is y=x.
Run from this folder: writes the SVGs and index.html, then checks the symmetry of the renders.
"""
import html, json, math, pathlib, re, subprocess, sys, tempfile
from math import sin, cos, pi, radians, hypot
from PIL import Image, ImageChops, ImageStat
from designs import CATEGORIES, POWERS, slug

# SVG matrices (a b c d).
D4 = ["1 0 0 1", "-1 0 0 1", "1 0 0 -1", "-1 0 0 -1", "0 1 1 0", "0 -1 1 0", "0 1 -1 0", "0 -1 -1 0"]

def fit(shapes, radius, recentre):
    """Scale point shapes so the farthest point sits at `radius`."""
    pts = [p for s in shapes for p in s]
    dy = (min(y for _, y in pts) + max(y for _, y in pts)) / 2 if recentre else 0
    k = radius / max(hypot(x, y - dy) for x, y in pts)
    return ["M" + "L".join(f"{x*k:.1f} {(y-dy)*k:.1f}" for x, y in s) for s in shapes]

def paths(ds, matrices):
    return "".join(f'<path transform="matrix({m} 0 0)" d="{d}"/>' for m in matrices for d in ds)

def ring(i):
    """Family ring number i: a circle plus one D4-symmetric decoration."""
    c = lambda x, y, r: f"M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0"
    at = lambda a, r: f"{r*sin(radians(a)):.1f} {-r*cos(radians(a)):.1f}"
    base = c(0, 0, 87)
    extra = [
        [c(0, 0, 93)],                                                      # double
        [c(0, -87, 4), c(61.5, -61.5, 4)],                                  # dots
        ["M0 -87V-97", "M61.5 -61.5L68 -68"],                               # ticks
        [c(0, -94, 2), c(36, -87, 2)],                                      # outer beads
        [f"M{at(0,87)}L{at(7,95)}L{at(14,87)}", f"M{at(31,87)}L{at(38,95)}L{at(45,87)}"],  # teeth
        [f"M{at(0,87)}Q{at(11,99)} {at(22.5,87)}Q{at(34,99)} {at(45,87)}"],  # scallops
        [f"M{at(8,93)}A93 93 0 0 1 {at(37,93)}"],                           # broken outer
        [f"M{at(0,97)}L{at(45,93)}"],                                       # octagon
        [c(0, -87, 7)],                                                     # big beads
        ["M-5 -96L0 -87L5 -96", f"M{at(42,96)}L{at(45,87)}"],               # arrows
        [c(0, 0, 90), c(0, 0, 96)],                                         # triple
        [f"M{at(x,87)}L{at(x,95)}" for x in (5, 11, 17, 28, 34, 40)],       # dashes
        [f"M{at(0,97)}L{at(6,91)}L{at(0,85)}L{at(-6,91)}Z", c(65, -65, 3)],  # jewels
    ][i]
    return paths([base], D4[:1]) + paths(extra, D4)

COLORS = ["#b5471f", "#1f5fa8", "#8a5a00", "#8b2f5c", "#2f6b2a", "#5b3a9e", "#0f6f73",
          "#35469c", "#6e4a2f", "#4a4e78", "#a32c35", "#5d6014", "#333333"]

def svg(label, color, width, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200" width="400" height="400" role="img" '
            f'aria-label="{html.escape(label)}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</svg>\n')

def read_list():
    cats, current = {}, None
    for line in pathlib.Path("../superpowers.md").read_text().splitlines():
        if line.startswith("## "):
            current = line[3:].split(" (")[0]
        elif line.startswith("- **") and current != "Judgment calls":
            cats.setdefault(current, []).append(re.match(r"- \*\*(.+?)\*\*", line)[1])
    return cats

cats = read_list()
names = [n for ps in cats.values() for n in ps]
assert list(cats) == list(CATEGORIES), (list(cats), list(CATEGORIES))
assert {slug(n) for n in names} == set(POWERS), set(POWERS) ^ {slug(n) for n in names}

logos, sections = {}, []
for i, (cat, powers) in enumerate(cats.items()):
    shapes = CATEGORIES[cat]
    ds = shapes if isinstance(shapes[0], str) else fit(shapes, 79, recentre=False)
    key = f"category-{slug(cat)}"
    logos[key] = svg(cat, COLORS[i], 2.2, ring(i) + paths(ds, D4))
    cards = []
    for n in powers:
        k = f"power-{slug(n)}"
        body = f'<g transform="rotate(45)">{paths(fit(POWERS[slug(n)], 76, recentre=True), D4[:2])}</g>'
        logos[k] = svg(n, COLORS[i], 1.7, ring(i) + body)
        cards.append(f"<figure>{logos[k]}<figcaption>{html.escape(n)}</figcaption></figure>")
    sections.append(f'<section><h2 style="color:{COLORS[i]}">{logos[key]}{html.escape(cat)} <small>{len(powers)}</small></h2><div>{"".join(cards)}</div></section>')

assert len(set(logos.values())) == len(logos), "duplicate logos"
for k, s in logos.items():
    pathlib.Path(f"{k}.svg").write_text(s)

STYLE = """body{margin:0 auto;max-width:980px;padding:20px;background:#f6f1e7;color:#222;font:15px system-ui,sans-serif}
div{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:18px}
figure{margin:0;text-align:center;content-visibility:auto;contain-intrinsic-size:auto 170px}figure svg{width:100%;height:auto}
h2{display:flex;align-items:center;gap:14px}h2 svg{width:110px;height:110px}small{opacity:.6}"""
page = (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        f'<title>Superpower logos</title><style>{STYLE}</style><h1>Superpower logos: {len(cats)} categories, {len(names)} powers</h1>{"".join(sections)}')
pathlib.Path("index.html").write_text(page)

RENDER = """
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [dir, names] = [process.argv[1], JSON.parse(process.argv[2])];
  const b = await chromium.launch();
  const one = await b.newPage({ viewport: { width: 400, height: 400 } });
  for (const n of names) {
    await one.setContent('<body style="margin:0;background:#fff">' + fs.readFileSync(n + '.svg', 'utf8'));
    await one.screenshot({ path: dir + '/' + n + '.png' });
  }
  const page = await b.newPage({ viewport: { width: 1000, height: 800 } });
  await page.setContent(fs.readFileSync('index.html', 'utf8').replaceAll('content-visibility:auto;', ''));
  const sections = await page.$$('section');
  for (let i = 0; i < sections.length; i++) await sections[i].screenshot({ path: dir + '/section' + i + '.png' });
  await b.close();
})();
"""

# Optional argument: a folder that keeps the renders for eyeballing.
with tempfile.TemporaryDirectory() as tmp:
    out = sys.argv[1] if len(sys.argv) > 1 else tmp
    subprocess.run(["node", "-e", RENDER, out, json.dumps(list(logos))], check=True)
    T, bad = Image.Transpose, []
    for name in logos:
        im = Image.open(f"{out}/{name}.png").convert("L")
        diff = lambda op: ImageStat.Stat(ImageChops.difference(im, im.transpose(op))).mean[0]
        x, y = diff(T.FLIP_LEFT_RIGHT), diff(T.FLIP_TOP_BOTTOM)
        d1, d2 = diff(T.TRANSPOSE), diff(T.TRANSVERSE)
        if name.startswith("category"):
            ok = max(x, y, d1, d2) < 1.2
        else:  # one diagonal must mirror, x and y must not
            ok = min(d1, d2) < 1.2 and max(x, y) > 1.5
        if not ok:
            bad.append((name, round(x, 2), round(y, 2), round(d1, 2), round(d2, 2)))
    assert not bad, bad
print(f"{len(logos)} logos, symmetry ok")
