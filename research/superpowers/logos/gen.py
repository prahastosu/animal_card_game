"""Line-mandala logos. Symmetry is by construction; run to write SVGs, sheet.png and check mirroring."""
import json, pathlib, subprocess, tempfile
from PIL import Image, ImageChops, ImageStat

def circ(x, y, r):
    return f"M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0"

# SVG matrices. The 8 mirrors/rotations of a square = x=0, y=0, y=x, y=-x symmetry.
D4 = ["1 0 0 1", "-1 0 0 1", "1 0 0 -1", "-1 0 0 -1", "0 1 1 0", "0 -1 1 0", "0 1 -1 0", "0 -1 -1 0"]

def paths(ds, matrices):
    return "".join(f'<path transform="matrix({m} 0 0)" d="{d}"/>' for m in matrices for d in ds)

# Family ring: must itself be D4 symmetric.
RING = {
    "elements": paths([circ(0,0,92), circ(0,0,86)], D4[:1]),
    "mind": paths([circ(0,0,89)], D4[:1]) + paths([circ(0,-89,4), circ(63,-63,4)], D4),
    "senses": paths([circ(0,0,86), "M0 -86V-96", "M61 -61L68 -68"], D4),
}
COLOR = {"elements": "#b5471f", "mind": "#5b3a9e", "senses": "#0f6f73"}

# Categories: one eighth, repeated by D4.
CATEGORIES = {
    "elements": [ "M0 -80L14 -46L0 -24L-14 -46Z", "M0 -66L6 -48L0 -36",
                  "M0 -24C20 -40 42 -40 57 -57C40 -42 40 -20 24 0", circ(0,-54,3), circ(36,-36,9) ],
    "mind": [ "M0 -12C30 -20 16 -58 0 -74", "M0 -24C18 -30 12 -48 0 -54", "M0 -12C24 -34 48 -34 52 -52", circ(52,-52,8), circ(0,-74,5) ],
    "senses": [ "M-30 -52Q0 -82 30 -52Q0 -22 -30 -52Z", circ(0,-52,10), circ(0,-52,4), "M0 0L30 -52", "M0 -24L18 -18" ],
}

# Powers: one abstract quarter (mostly u>=0, v<=0) built from repeated curves, mirrored on
# both axes, then turned 45 degrees, so the mirror lines are the two diagonals.
def fire():      # tongues bursting from one ember, longest in the middle
    return [f"M0 -4C{8+i*13} {-12-i} {-6+i*5} {-40+i*3} {i*11} {-80+i*i*3+i*4}" for i in range(6)]

def water():     # stacked swells
    return [f"M0 {y}C{w*.25} {y} {w*.3} {y+13} {w*.55} {y+10}S{w*.8} {y-10} {w} {y}"
            for y, w in ((-64+i*11, 62-abs(i-3)*8) for i in range(6))]

def telepathy(): # two mirrored sources whose rings interfere
    return [circ(30, 0, r) for r in (4, 10, 18, 27, 37, 48)]

def mind_control():  # rings dragged toward one point, held by threads
    return ([circ(0, -66+i*9, 6+i*9) for i in range(5)] +
            [f"M0 -72Q{18+i*13} {-44+i*5} {6+i*10} 0" for i in range(5)])

def lie_detection():  # a calm rhythm that breaks into a jagged one
    rows = (-52, -37, -22, -7)
    calm = [f"M0 {y}Q14 {y-9} 28 {y}" for y in rows]
    broken = [f"M28 {y}L34 {y-10}L40 {y+7}L47 {y-13}L54 {y+6}L60 {y-3}H{72+y*.3}" for y in rows]
    return calm + broken + ["M28 -64V0"]

def appraisal():  # sight lines weaving a facet: string art
    return [f"M0 {-78+i*9.75}L{i*6} 0" for i in range(9)] + [circ(0, -30, 8)]

POWERS = {"fire": ("elements", fire()), "water": ("elements", water()), "telepathy": ("mind", telepathy()),
          "mind-control": ("mind", mind_control()), "lie-detection": ("senses", lie_detection()),
          "appraisal": ("senses", appraisal())}

def svg(color, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200" width="400" height="400" '
            f'fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>\n')

logos = {}
for name, ds in CATEGORIES.items():
    logos[f"category-{name}"] = svg(COLOR[name], RING[name] + paths(ds, D4))
for name, (cat, ds) in POWERS.items():
    logos[f"power-{name}"] = svg(COLOR[cat], RING[cat] + f'<g transform="rotate(45) scale(.92)" stroke-width="1.7">{paths(ds, D4[:4])}</g>')

for name, s in logos.items():
    pathlib.Path(f"{name}.svg").write_text(s)

def cell(name, size):
    return logos[name].replace('width="400" height="400"', f'width="{size}" height="{size}"')

def row(title, names):
    cells = "".join(f'<figure>{cell(n,200)}<div>{cell(n,64)}{cell(n,32)}</div><figcaption>{n.split("-",1)[1].replace("-"," ")}</figcaption></figure>' for n in names)
    return f"<h2>{title}</h2><section>{cells}</section>"

sheet = ('<body style="margin:24px;background:#f6f1e7;font:15px sans-serif;width:660px">'
         '<style>section{display:flex;flex-wrap:wrap;gap:20px}figure{margin:0;text-align:center;width:200px}div{display:flex;gap:12px;justify-content:center;align-items:center}</style>'
         + row("Categories: 4 mirror lines", [n for n in logos if n.startswith("category")])
         + row("Powers: 2 diagonal mirror lines", [n for n in logos if n.startswith("power")]) + "</body>")

RENDER = """
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [dir, names] = [process.argv[1], JSON.parse(process.argv[2])];
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 708, height: 400 }, deviceScaleFactor: 2 });
  await page.setContent(fs.readFileSync(dir + '/sheet.html', 'utf8'));
  await page.screenshot({ path: 'sheet.png', fullPage: true });
  const one = await b.newPage({ viewport: { width: 400, height: 400 } });
  for (const n of names) {
    await one.setContent('<body style="margin:0;background:#fff">' + fs.readFileSync(n + '.svg', 'utf8'));
    await one.screenshot({ path: dir + '/' + n + '.png' });
  }
  await b.close();
})();
"""

with tempfile.TemporaryDirectory() as tmp:
    pathlib.Path(tmp, "sheet.html").write_text(sheet)
    subprocess.run(["node", "-e", RENDER, tmp, json.dumps(list(logos))], check=True)
    T = Image.Transpose
    for name in logos:
        im = Image.open(f"{tmp}/{name}.png").convert("L")
        diff = lambda op: ImageStat.Stat(ImageChops.difference(im, im.transpose(op))).mean[0]
        d = {k: diff(op) for k, op in [("x", T.FLIP_LEFT_RIGHT), ("y", T.FLIP_TOP_BOTTOM), ("d1", T.TRANSPOSE), ("d2", T.TRANSVERSE)]}
        print(name, {k: round(v, 2) for k, v in d.items()})
        if name.startswith("category"):
            assert max(d.values()) < 1, name
        else:
            assert max(d["d1"], d["d2"]) < 1 and max(d["x"], d["y"]) > 2, name
print("symmetry ok")
