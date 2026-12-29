"""Animated showcase cards for every power, written to cards.html.

Reuses the shapes in geo.py; text and movement come from card_text.py. A moving layer is
flattened on its own so it has no hairlines. Only scale and opacity move, so every frame keeps
all four mirrors. Run from this folder (add -B to skip the cache); it also checks the page.
"""
import html, math, pathlib, re, subprocess, sys, tempfile
from PIL import Image, ImageChops, ImageStat
from shapely.geometry import MultiPolygon, Point, Polygon
from designs import slug
from card_text import CARDS

# geo.py builds its whole page when run, so take only the shapes and helpers from it.
SOURCE = pathlib.Path("geo.py").read_text()
exec(SOURCE.split("CATEGORIES = {")[0])
exec(SOURCE[SOURCE.index("CATEGORIES = {"):SOURCE.index("def read_list")])
exec(SOURCE[SOURCE.index("def outline"):SOURCE.index("def svg(")])

def path_d(g):
    parts = [p for p in getattr(g, "geoms", [g]) if not p.is_empty and p.area > 1]
    rings = [r for p in parts for r in (p.exterior, *p.interiors)]
    return "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in r.coords[:-1]) + "Z" for r in rings)

def geometry(d):
    """Turn a flattened path back into one polygon set (even-odd)."""
    g = Polygon()
    for ring_ in re.findall(r"M([^Z]*)Z", d):
        pts = [tuple(map(float, p.split())) for p in ring_.split("L")]
        g = g.symmetric_difference(Polygon(pts).buffer(0))
    return g

def bands(d):
    """Split a logo into up to three layers by distance from the centre: inner, middle, outer.

    Whole pieces are kept together when the logo has enough of them; a logo that is mostly one
    connected shape is sliced into rings instead. Both splits keep all four mirrors.
    """
    g = geometry(d)
    pieces = [p for p in getattr(g, "geoms", [g]) if p.area > 1]
    far = [max(math.hypot(*c) for c in p.exterior.coords) for p in pieces]
    # distances within 1.5 count as the same ring, so mirrored twins never land in different layers
    ring_of, radii = {}, []
    for r, i in sorted((r, i) for i, r in enumerate(far)):
        if not radii or r - radii[-1] > 1.5:
            radii.append(r)
        else:
            radii[-1] = r
        ring_of[i] = len(radii) - 1
    top = max(math.hypot(*c) for p in pieces for c in p.exterior.coords)
    if len(radii) >= 3 and sum(p.area for i, p in enumerate(pieces) if ring_of[i] == len(radii) - 1) < .75 * g.area:
        cut = [len(radii)//3, 2*len(radii)//3]
        groups = [[p for i, p in enumerate(pieces) if (ring_of[i] >= cut[0]) + (ring_of[i] >= cut[1]) == k] for k in range(3)]
        return [path_d(MultiPolygon(group)) for group in groups if group]
    disc = lambda r: Point(0, 0).buffer(r, 64)
    edges = [0, top * .4, top * .7, top + 1]
    out = [path_d(g.intersection(disc(b).difference(disc(max(a - .3, 0))) if a else disc(b))) for a, b in zip(edges, edges[1:])]
    return [x for x in out if x]

def layer(d, cls, delay=0.0):
    return f'<path class="m {cls}" style="animation-delay:{delay:g}s" d="{d}"/>'

def animate(move, d):
    parts = bands(d)
    n = len(parts)
    step = {"burst": lambda i: -2.4 + i*.8, "pull": lambda i: -2.4 + (n-1-i)*.8, "ripple": lambda i: i*.3,
            "beat": lambda i: i*.08, "shake": lambda i: i*.12, "build": lambda i: i*.45,
            "fade": lambda i: (n-1-i)*.45, "flash": lambda i: -(i % 2)*1.0, "breathe": lambda i: i*.5}[move]
    return "".join(layer(x, move, step(i)) for i, x in enumerate(parts))

def shaped(shapes, cls, delay=0):
    return layer(flatten(shapes), cls, delay)

def satellites(k, R, w, delay):
    """The same ring (a dot when w == R) on all four arms, each pulsing about its own centre."""
    out = ""
    for x, y in ((0, -k), (k, 0), (0, k), (-k, 0)):
        d = circ(x, y, R) + ("" if w >= R else circ(x, y, R - w))
        out += f'<path class="m send" style="animation-delay:{delay}s;transform-origin:{x}px {y}px" d="{d}"/>'
    return out

# Movements made by hand for the three approved sample cards.
BY_HAND = {
    "Fire": shaped(T(20,52,24), "burst") + shaped(T(50,72,16), "burst", -1.6) + shaped(T(71,90,9), "burst", -.8)
            + shaped(gT(34,66,10), "burst", -1.2) + shaped(gT(68,86,5), "burst", -.4) + shaped(CO(22,10), "beat"),
    "Gravity": shaped(T(80,66,11), "pull") + shaped(T(58,32,18), "pull", -1.6) + shaped(gT(78,34,11), "pull", -.8)
               + shaped(gD(92,4), "pull", -1.2) + shaped(CD(24), "beat"),
    "Telepathy": satellites(52,5,5,0) + satellites(52,17,6,.25) + satellites(52,32,6,.5)
                 + shaped(gD(65,8), "send", .9) + shaped(CX(14), "send", 1.2),
}

# Category and the "includes" line come from the research list.
cats, current = {}, None
for line in pathlib.Path("../superpowers.md").read_text().splitlines():
    if line.startswith("## "):
        current = line[3:].split(" (")[0]
    m = re.match(r"- \*\*(.+?)\*\*: [^(]*(?:\((.*)\))?", line)
    if m and current != "Judgment calls":
        # leave out the research notes such as "lava is earth + fire"
        includes = "; ".join(x for x in (m[2] or "").split("; ") if "+" not in x and not x.startswith("covers"))
        cats.setdefault(current, []).append((m[1], includes))
names = [n for ps in cats.values() for n, _ in ps]
assert list(cats) == list(CATEGORIES)
assert set(names) == set(CARDS), set(names) ^ set(CARDS)

sections, filters, rules = "", "", ""
for i, (cat, powers) in enumerate(cats.items()):
    color = COLORS[i]
    sections += f'<section class="c{i}" style="--c:{color}"><svg class="def" aria-hidden="true"><symbol id="e{i}" viewBox="-100 -100 200 200"><circle r="99" fill="{color}"/><path fill="{BG}" fill-rule="evenodd" d="{flatten(CATEGORIES[cat])}"/></symbol></svg><h2>{html.escape(cat)} <small>{len(powers)}</small></h2><div class="grid">'
    for name, includes in powers:
        move, text = CARDS[name]
        key = slug(name)
        whole = flatten(POWERS[key])
        more = f'<p class="more"><b>Includes</b> {html.escape(includes)}</p>' if includes else ""
        sections += (f'<div class="slot"><article><header><h3>{html.escape(name)}</h3><svg class="emblem" aria-hidden="true"><use href="#e{i}"/></svg></header>'
                     f'<svg class="art" viewBox="-110 -110 220 220" role="img" aria-label="{html.escape(name)} mandala">'
                     f'<path class="ghost" d="{whole}"/>{BY_HAND.get(name) or animate(move, whole)}</svg>'
                     f'<p>{html.escape(text)}</p>{more}<footer>{html.escape(cat)}</footer>'
                     f'<label class="zoom"><input type="checkbox" aria-label="Enlarge {html.escape(name)}"><span></span></label></article></div>')
    sections += "</div></section>"
    filters += f'<input type="radio" name="f" id="f{i}"><label for="f{i}" style="--c:{color}">{html.escape(cat)}</label>'
    rules += f"body:has(#f{i}:checked) section:not(.c{i}){{display:none}}"

# No script: the filter, the enlarge and the movement are all CSS. Movement is off for people who
# ask for reduced motion and on paper, where the whole logo shows instead.
STYLE = f"""body{{margin:0;padding:20px;background:#2a2622;color:#f6f1e7;font:15px/1.45 system-ui,sans-serif}}
h1{{text-align:center;font-size:22px}}h2{{text-align:center;font-size:18px;margin:36px 0 14px}}small{{opacity:.6}}
nav{{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}}
nav input{{position:absolute;opacity:0}}nav label{{padding:6px 12px;border-radius:99px;border:2px solid color-mix(in srgb,var(--c,#f6f1e7) 65%,#fff);cursor:pointer;font-size:13px}}
nav input:checked+label{{background:var(--c,#f6f1e7);color:#fff}}#all:checked+label{{color:#222}}nav input:focus-visible+label{{outline:3px solid #fff}}
.grid{{display:flex;flex-wrap:wrap;gap:24px;justify-content:center}}.slot{{width:min(340px,100%)}}.def{{position:absolute;width:0;height:0}}
article{{position:relative;box-sizing:border-box;height:100%;padding:18px 20px;background:{BG};color:#222;border:6px solid var(--c);border-radius:18px;content-visibility:auto;contain-intrinsic-size:auto 600px;display:flex;flex-direction:column}}
header{{display:flex;justify-content:space-between;align-items:center;gap:10px}}h3{{margin:0;color:var(--c);text-transform:uppercase;letter-spacing:.06em;font-size:19px}}
.emblem{{width:44px;height:44px;flex:none}}.art{{width:100%;aspect-ratio:1;fill:var(--c);fill-rule:evenodd;margin:6px 0}}
p{{margin:6px 0}}.more{{font-size:13px;opacity:.75}}footer{{margin-top:auto;padding:10px 90px 0 0;font-size:12px;font-weight:700;color:var(--c);text-transform:uppercase}}
.zoom{{position:absolute;right:14px;bottom:12px;cursor:pointer}}.zoom input{{position:absolute;opacity:0}}
.zoom span{{display:block;padding:4px 10px;border:2px solid var(--c);border-radius:99px;font-size:12px;color:var(--c);font-weight:700}}
.zoom span::after{{content:"Enlarge"}}.zoom input:checked+span::after{{content:"Close"}}.zoom input:focus-visible+span{{outline:3px solid #222}}
.slot:has(:checked){{min-height:600px}}
article:has(:checked){{content-visibility:visible;position:fixed;z-index:9;inset:0;margin:auto;width:min(94vw,560px,68vh);height:max-content;max-height:96vh;overflow:auto;box-shadow:0 0 0 100vmax #000c}}
.m{{display:none}}
@media screen and (prefers-reduced-motion:no-preference){{
.m{{display:inline}}.ghost{{opacity:.16}}
.burst{{animation:burst 2.4s ease-out infinite}}.pull{{animation:pull 2.4s ease-in infinite}}
.beat{{animation:beat 1.2s ease-in-out infinite}}.send{{animation:send 2.4s ease-in-out infinite}}
.ripple{{animation:send 2.4s ease-in-out infinite}}.shake{{animation:shake 1.6s ease-in-out infinite}}
.build{{animation:build 3s ease-out infinite}}.fade{{animation:fade 3s ease-in-out infinite}}
.flash{{animation:flash 2s steps(1,end) infinite}}.breathe{{animation:breathe 3.6s ease-in-out infinite}}}}
@keyframes burst{{0%{{transform:scale(.45);opacity:0}}25%{{opacity:1}}70%{{opacity:1}}100%{{transform:scale(1.18);opacity:0}}}}
@keyframes pull{{0%{{transform:scale(1.18);opacity:0}}30%{{opacity:1}}80%{{opacity:1}}100%{{transform:scale(.4);opacity:0}}}}
@keyframes beat{{50%{{transform:scale(1.14)}}}}
@keyframes send{{0%,100%{{transform:scale(1);opacity:.3}}25%{{transform:scale(1.14);opacity:1}}60%{{transform:scale(1);opacity:.3}}}}
@keyframes shake{{0%,40%,100%{{transform:scale(1)}}10%{{transform:scale(1.15)}}20%{{transform:scale(.9)}}30%{{transform:scale(1.07)}}}}
@keyframes build{{0%{{transform:scale(.6);opacity:0}}30%,80%{{transform:scale(1);opacity:1}}100%{{transform:scale(1);opacity:0}}}}
@keyframes fade{{0%,20%{{transform:scale(1);opacity:1}}60%,75%{{transform:scale(1.08);opacity:0}}100%{{transform:scale(1);opacity:1}}}}
@keyframes flash{{0%{{opacity:1}}50%{{opacity:.15}}}}
@keyframes breathe{{50%{{transform:scale(.86)}}}}
{rules}"""
page = (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        f'<title>Superpower cards</title><style>{STYLE}</style><h1>{len(names)} superpowers</h1>'
        f'<nav aria-label="Category"><input type="radio" name="f" id="all" checked><label for="all">All</label>{filters}</nav>{sections}')
pathlib.Path("cards.html").write_text(page)

RENDER = """
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[1];
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1130, height: 900 } });
  await page.goto('file://' + process.cwd() + '/cards.html');
  await page.addStyleTag({ content: 'article{content-visibility:visible !important}' });
  const arts = await page.$$('.art');
  // each moment is a fresh page frozen from its first paint: jumping in time left half-repainted pictures
  for (const i of [0, 1]) {
    const still = await b.newPage({ viewport: { width: 1130, height: 900 } });
    await still.goto('file://' + dir + `/t${i}.html`);
    const sections = await still.$$('section');
    for (let k = 0; k < sections.length; k += 4) await sections[k].screenshot({ path: `${dir}/sec${i}-${k}.png` });
    // the pictures alone, stacked at whole pixels, so a half-pixel offset cannot fake a mismatch
    await still.goto('file://' + dir + `/a${i}.html`);
    const arts = await still.$$('.art');
    for (let k = 0; k < arts.length; k++) await arts[k].screenshot({ path: `${dir}/art${i}-${k}.png` });
    await still.close();
  }
  await page.click('label[for=f5]');
  const shown = await page.$$eval('section', s => s.filter(x => x.offsetParent).length);
  if (shown !== 1) throw new Error('filter shows ' + shown);
  await page.setViewportSize({ width: 390, height: 800 });
  await page.screenshot({ path: `${dir}/phone.png` });
  await page.locator('section.c5 .zoom span').first().click();
  await page.screenshot({ path: `${dir}/zoom.png` });
  const box = await page.locator('section.c5 article').first().boundingBox();
  if (box.x < 0 || box.y < 0 || box.width > 390 || box.height > 800) throw new Error('enlarged card off screen ' + JSON.stringify(box));
  await page.locator('section.c5 .zoom span').first().click();
  await page.emulateMedia({ reducedMotion: 'reduce' });
  if (await page.evaluate(() => document.getAnimations().length)) throw new Error('reduced motion still animates');
  await b.close();
})();
"""
with tempfile.TemporaryDirectory() as tmp:
    out = sys.argv[1] if len(sys.argv) > 1 else tmp
    for i, t in enumerate((.7, 1.9)):
        frozen = re.sub(r"animation-delay:(-?[\d.]+)s", lambda m: f"animation-delay:{float(m[1]) - t:g}s", page)
        rule = "article{content-visibility:visible!important}.m{animation-play-state:paused!important}"
        pathlib.Path(out, f"t{i}.html").write_text(frozen.replace("</style>", rule + "</style>"))
        alone = "".join(re.findall(r'<svg class="art".*?</svg>', frozen, re.S))
        bare = rule + f"body{{margin:0;padding:0;display:block;background:{BG}}}.art{{display:block;width:288px;height:288px;margin:0;fill:#222}}"
        pathlib.Path(out, f"a{i}.html").write_text(f"<!doctype html><style>{STYLE}{bare}</style>{alone}")
    subprocess.run(["node", "-e", RENDER, out], check=True)
    bad = []
    for f in pathlib.Path(out).glob("art*.png"):
        im = Image.open(f).convert("L")
        assert im.width == im.height, (f.name, im.size)   # a half-pixel offset would fake a mismatch
        worst = max(ImageStat.Stat(ImageChops.difference(im, im.transpose(o))).mean[0]
                    for o in (Image.Transpose.FLIP_LEFT_RIGHT, Image.Transpose.FLIP_TOP_BOTTOM, Image.Transpose.TRANSPOSE))
        if worst >= 2.5:
            bad.append((f.name, round(worst, 2)))
    assert not bad, bad[:10]
print(f"{len(names)} cards, frames symmetric, filter, enlarge and reduced motion ok")
