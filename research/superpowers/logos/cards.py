"""Animated showcase cards (sample: three powers), written to cards.html.

Reuses the shapes in geo.py. A layer is flattened on its own so it can move without hairlines.
Only scale and opacity move, about the centre or about each circle's own centre, so every
frame keeps all four mirrors. Run from this folder; it also checks frames for symmetry.
"""
import html, pathlib, re, subprocess, sys, tempfile
from PIL import Image, ImageChops, ImageStat

# geo.py builds its whole page when run, so take only the shapes and helpers from it.
SOURCE = pathlib.Path("geo.py").read_text()
exec(SOURCE.split("def read_list")[0])
exec(SOURCE[SOURCE.index("def outline"):SOURCE.index("def svg(")])

def path(shapes, cls, delay=0):
    return f'<path class="{cls}" style="animation-delay:{delay}s" fill-rule="evenodd" d="{flatten(shapes)}"/>'

def satellites(k, R, w, delay):
    """The same ring (a dot when w == R) on all four arms, each pulsing about its own centre."""
    out = ""
    for x, y in ((0, -k), (k, 0), (0, k), (-k, 0)):
        d = circ(x, y, R) + ("" if w >= R else circ(x, y, R - w))
        out += f'<path class="send" style="animation-delay:{delay}s;transform-origin:{x}px {y}px" fill-rule="evenodd" d="{d}"/>'
    return out

ART = {
    # sparks leave the core and fade as they rise
    "Fire": path(T(20,52,24), "burst") + path(T(50,72,16), "burst", -1.6) + path(T(71,90,9), "burst", -.8)
            + path(gT(34,66,10), "burst", -1.2) + path(gT(68,86,5), "burst", -.4) + path(CO(22,10), "beat"),
    # everything falls inward and the mass swells as it takes it
    "Gravity": path(T(80,66,11), "pull") + path(T(58,32,18), "pull", -1.6) + path(gT(78,34,11), "pull", -.8)
               + path(gD(92,4), "pull", -1.2) + path(CD(24), "beat"),
    # a thought leaves each mind ring by ring, then lands in the middle
    "Telepathy": satellites(52,5,5,0) + satellites(52,17,6,.25) + satellites(52,32,6,.5)
                 + path(gD(65,8), "send", .9) + path(CX(14), "send", 1.2),
}
TEXT = {
    "Fire": "Create and command flame and heat, from a single spark to a wall of fire. The user can aim it, feed it or smother it.",
    "Gravity": "Change how hard the world pulls. The user can pin things to the ground, make them drift, or gather them toward one point.",
    "Telepathy": "Read and send thoughts without a word. The user can link minds together and close their own against intruders.",
}

# Category and the "includes" line come from the research list.
info, current = {}, None
for line in pathlib.Path("../superpowers.md").read_text().splitlines():
    if line.startswith("## "):
        current = line[3:].split(" (")[0]
    m = re.match(r"- \*\*(.+?)\*\*: [^(]*(?:\((.*)\))?", line)
    if m:
        info[m[1]] = (current, m[2] or "")
ORDER = list(CATEGORIES)

def emblem(cat, color):
    return (f'<svg class="emblem" viewBox="-100 -100 200 200" aria-hidden="true"><circle r="99" fill="{color}"/>'
            f'<path fill="{BG}" fill-rule="evenodd" d="{flatten(CATEGORIES[cat])}"/></svg>')

cards = ""
for name, art in ART.items():
    cat, includes = info[name]
    color = COLORS[ORDER.index(cat)]
    cards += (f'<article style="--c:{color}"><header><h2>{name}</h2>{emblem(cat, color)}</header>'
              f'<svg class="art" viewBox="-110 -110 220 220" role="img" aria-label="{name} mandala">'
              # the whole approved logo stays faintly behind the moving layers
              f'<path class="ghost" fill-rule="evenodd" d="{flatten(POWERS[name.lower()])}"/>{art}</svg>'
              f'<p>{html.escape(TEXT[name])}</p><p class="more"><b>Includes</b> {html.escape(includes)}</p>'
              f'<footer>{html.escape(cat)}</footer></article>')

# Motion is CSS only (no script), and off for people who ask their device for reduced motion.
STYLE = f"""body{{margin:0;padding:20px;background:#2a2622;display:flex;flex-wrap:wrap;gap:24px;justify-content:center;font:15px/1.45 system-ui,sans-serif}}
article{{box-sizing:border-box;width:min(340px,100%);padding:18px 20px;background:{BG};color:#222;border:6px solid var(--c);border-radius:18px;content-visibility:auto;contain-intrinsic-size:auto 600px;display:flex;flex-direction:column}}
header{{display:flex;justify-content:space-between;align-items:center}}h2{{margin:0;color:var(--c);text-transform:uppercase;letter-spacing:.08em;font-size:21px}}
.emblem{{width:44px;height:44px}}.ghost{{opacity:.16}}.art{{width:100%;aspect-ratio:1;fill:var(--c);margin:6px 0}}
p{{margin:6px 0}}.more{{font-size:13px;opacity:.75}}footer{{margin-top:auto;padding-top:10px;font-size:12px;font-weight:700;color:var(--c);text-transform:uppercase}}
@media (prefers-reduced-motion:no-preference){{
.burst{{animation:burst 2.4s ease-out infinite}}.pull{{animation:pull 2.4s ease-in infinite}}
.beat{{animation:beat 1.2s ease-in-out infinite}}.send{{animation:send 2.4s ease-in-out infinite}}}}
@keyframes burst{{0%{{transform:scale(.45);opacity:0}}25%{{opacity:1}}70%{{opacity:1}}100%{{transform:scale(1.18);opacity:0}}}}
@keyframes pull{{0%{{transform:scale(1.18);opacity:0}}30%{{opacity:1}}80%{{opacity:1}}100%{{transform:scale(.4);opacity:0}}}}
@keyframes beat{{50%{{transform:scale(1.14)}}}}
@keyframes send{{0%,100%{{transform:scale(1);opacity:.3}}25%{{transform:scale(1.14);opacity:1}}60%{{transform:scale(1);opacity:.3}}}}"""
pathlib.Path("cards.html").write_text(
    f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
    f'<title>Superpower cards</title><style>{STYLE}</style>{cards}')

RENDER = """
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[1];
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1130, height: 700 } });
  await page.goto('file://' + process.cwd() + '/cards.html');
  for (const [i, t] of [0, 500, 1100, 1900].entries()) {
    await page.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), t);
    await page.screenshot({ path: `${dir}/frame${i}.png`, fullPage: true });
    const arts = await page.$$('.art');
    for (let k = 0; k < arts.length; k++) await arts[k].screenshot({ path: `${dir}/art${i}-${k}.png` });
  }
  await page.emulateMedia({ reducedMotion: 'reduce' });
  if (await page.evaluate(() => document.getAnimations().length)) throw new Error('reduced motion still animates');
  await page.screenshot({ path: `${dir}/still.png`, fullPage: true });
  await b.close();
})();
"""
with tempfile.TemporaryDirectory() as tmp:
    out = sys.argv[1] if len(sys.argv) > 1 else tmp
    subprocess.run(["node", "-e", RENDER, out], check=True)
    for f in sorted(pathlib.Path(out).glob("art*.png")):
        im = Image.open(f).convert("L")
        side = min(im.size)
        im = im.crop((0, 0, side, side))
        worst = max(ImageStat.Stat(ImageChops.difference(im, im.transpose(o))).mean[0]
                    for o in (Image.Transpose.FLIP_LEFT_RIGHT, Image.Transpose.FLIP_TOP_BOTTOM, Image.Transpose.TRANSPOSE))
        assert worst < 2, (f.name, worst)
print("3 cards, frames symmetric, reduced motion ok")
