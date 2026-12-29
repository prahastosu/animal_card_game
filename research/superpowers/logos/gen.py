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

# Powers: drawn upright on the right half (x>=0), mirrored, then turned 45 degrees,
# so the only mirror line is a diagonal.
POWERS = {
    "fire": ("elements", ["M0 -70C8 -46 40 -30 40 8C40 34 22 52 0 52", "M0 -40C4 -20 24 -8 22 16C21 32 12 40 0 40",
                          "M0 -8C2 4 12 10 10 22Q8 30 0 30", "M24 -26C34 -34 36 -44 32 -56C46 -44 50 -30 42 -14", "M0 62H30"]),
    "water": ("elements", ["M0 -68C14 -40 36 -18 36 8A36 36 0 0 1 0 44", "M0 -36C8 -20 20 -8 20 8A20 20 0 0 1 0 28",
                           "M0 54C12 46 24 62 36 54S52 50 58 54", "M0 64C12 56 24 72 36 64S46 60 50 62"]),
    "telepathy": ("mind", [circ(34,14,16), circ(34,14,5), "M34 -2C30 -30 14 -42 0 -42", "M20 6C16 -12 10 -20 0 -20",
                           "M46 2C52 -36 26 -62 0 -62", "M34 30V52H14"]),
    "mind-control": ("mind", ["M0 -66L12 -52L0 -38", circ(0,14,26), circ(0,14,14), circ(0,14,4),
                              "M6 -46L42 8", "M10 -54Q50 -40 54 4", "M26 14C34 40 20 54 0 56", circ(54,12,6), circ(42,16,4)]),
    "lie-detection": ("senses", ["M0 -68V50", "M0 -52H46", "M46 -52L30 -10H62Z", "M30 -10Q46 12 62 -10",
                                 "M0 50L26 62H0", "M0 -34C16 -34 16 -12 0 -12", circ(0,-60,8), "M0 14L8 24L0 34"]),
    "appraisal": ("senses", ["M0 -52H28L50 -26L0 46", "M0 -26H50", "M28 -52L18 -26L0 46", "M0 -52L18 -26",
                             "M56 -52V-38M49 -45H63", "M0 60H34", "M0 68H20"]),
}

def svg(color, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200" width="400" height="400" '
            f'fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>\n')

logos = {}
for name, ds in CATEGORIES.items():
    logos[f"category-{name}"] = svg(COLOR[name], RING[name] + paths(ds, D4))
for name, (cat, ds) in POWERS.items():
    logos[f"power-{name}"] = svg(COLOR[cat], RING[cat] + f'<g transform="rotate(45) scale(.92)">{paths(ds, D4[:2])}</g>')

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
         + row("Powers: 1 diagonal mirror line", [n for n in logos if n.startswith("power")]) + "</body>")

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
            assert min(d["d1"], d["d2"]) < 1 and max(d["x"], d["y"]) > 2, name
print("symmetry ok")
