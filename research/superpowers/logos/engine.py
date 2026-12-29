"""Shared parts of the morph card pages: shapes, the card builder and its checks.

A scene is a list of actors; actor(k) gives (outline, fill opacity, line width) at moment k = 0..4.
The shared outline helpers, Fire and Gravity come from morph.py.
"""
import html, math, pathlib, random, re, subprocess, sys, tempfile
from shapely.geometry import Polygon
from card_text import CARDS

SOURCE = pathlib.Path("geo.py").read_text()
exec(SOURCE.split("def read_list")[0])
exec(SOURCE[SOURCE.index("def outline"):SOURCE.index("def svg(")])
MORPH = pathlib.Path("morph.py").read_text()
exec(MORPH[MORPH.index("N, DUR ="):MORPH.index("def telepathy")])
N = 192                      # fine outlines while building; each path is thinned when written out
random.seed(11)
TAU = 2 * math.pi

# ---- extra shapes ----------------------------------------------------------
def box(x, y, w, h, turn=0):
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return even([(x + dx * c - dy * s, y + dx * s + dy * c) for dx, dy in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))])

def line(pts, w=1.3):
    """An open stroke as a thin ribbon."""
    return even(list(pts) + [(x + w * .6, y + w) for x, y in reversed(pts)])

def curve(f, steps=40):
    return [f(i / steps) for i in range(steps + 1)]

def seg(a, b, w=1.3):
    return line(curve(lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), 8), w)

def lens(x, y, angle, length, width):
    """A leaf or petal from (x, y) outwards."""
    c, s = math.cos(angle), math.sin(angle)
    side = lambda sign: [(x + c * length * t - s * sign * width * math.sin(math.pi * t),
                          y + s * length * t + c * sign * width * math.sin(math.pi * t)) for t in (i / 20 for i in range(21))]
    return even(side(1) + side(-1)[::-1][1:-1])

def poly(x, y, r, sides, turn=0.0):
    return even([(x + r * math.cos(turn + TAU * i / sides), y + r * math.sin(turn + TAU * i / sides)) for i in range(sides)])

def dome(x, y, rx, ry):
    return even([(x + rx * math.cos(math.pi + math.pi * i / 30), y + ry * math.sin(math.pi + math.pi * i / 30)) for i in range(31)])

def bowl(x, y, rx, ry):
    return even([(x + rx * math.cos(math.pi * i / 30), y + ry * math.sin(math.pi * i / 30)) for i in range(31)])

def blot(x, y, r, seed, wobble=.22):
    a, b = random.Random(seed).uniform(0, TAU), random.Random(seed + 1).uniform(0, TAU)
    return even([(x + r * (1 + wobble * math.sin(3*t + a) * math.sin(5*t + b) + wobble * .5 * math.sin(2*t + b)) * math.cos(t),
                  y + r * (1 + wobble * math.sin(3*t + a) * math.sin(5*t + b) + wobble * .5 * math.sin(2*t + b)) * math.sin(t))
                 for t in (TAU * i / 60 for i in range(60))])

def add(actors, make, *args):
    actors.append(lambda k: make(k, *args))

def sector(x, y, r0, r1, a0, a1):
    """A slice of a ring."""
    a = [a0 + (a1 - a0) * i / 16 for i in range(17)]
    return even([(x + r1 * math.cos(t), y + r1 * math.sin(t)) for t in a] + [(x + r0 * math.cos(t), y + r0 * math.sin(t)) for t in reversed(a)])

def each(actors, items, make):
    """One actor for each item; make(k, *item)."""
    for item in items:
        actors.append(lambda k, item=item: make(k, *item))

FACE = [(-20, 66), (-19, 44), (-32, 30), (-40, 10), (-41, -10), (-33, -30), (-16, -42), (6, -44), (24, -36),
        (35, -20), (37, -6), (46, 11), (37, 15), (38, 22), (34, 26), (36, 32), (30, 44), (14, 44), (13, 66)]

def head(x, y, size=1.0, side=1, w=.8):
    """The same fine profile as on the Telepathy card, facing right when side is 1."""
    ends = [FACE[0]] + FACE + [FACE[-1]]
    smooth = [tuple(.5 * (2*b[n] + (c[n]-a[n])*t + (2*a[n]-5*b[n]+4*c[n]-d[n])*t*t + (3*b[n]-a[n]-3*c[n]+d[n])*t**3) for n in (0, 1))
              for a, b, c, d in zip(ends, ends[1:], ends[2:], ends[3:]) for t in (i / 6 for i in range(6))] + [FACE[-1]]
    pts = [(x + side * size * px, y + size * py) for px, py in smooth]
    return even(pts + [(px, py + w) for px, py in reversed(pts)])

def person(x, y, r):
    """Head and shoulders, the one shape every page uses for a human."""
    head_ = [(x + .38 * r * math.cos(u), y - .62 * r + .38 * r * math.sin(u)) for u in (math.radians(124 + i * 292 / 24) for i in range(25))]
    side = [(x + px * r, y + py * r) for px, py in ((.24, -.3), (.56, -.2), (.76, 0), (.8, .3), (.8, 1), (-.8, 1), (-.8, .3), (-.76, 0), (-.56, -.2), (-.24, -.3))]
    return even(head_ + side)

# ---- page ------------------------------------------------------------------
SCALE = 4

def length(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:] + pts[:1]))

def anim(attr, values, mode=""):
    return (f'<animate attributeName="{attr}" dur="{DUR}s" repeatCount="indefinite"{mode} '
            f'keyTimes="{";".join(f"{t:g}" for t in TIMES)}" values="{";".join(values)}"/>')

EASE = f" calcMode='spline' keySplines='{';'.join(['.45 0 .25 1'] * (len(TIMES) - 1))}'"

def changing(attr, values):
    """An attribute that never changes needs no animation."""
    return ("", values[0]) if len(set(values)) == 1 else (anim(attr, values, EASE), values[0])

def card(title, scene):
    key = slug(title)
    source, actors = logo_pieces(key, COLOR), scene()
    moving = ""
    for i in range(max(len(source), len(actors))):
        shape, fill = source[i % len(source)]
        states = [actors[i](k) for k in range(5)] if i < len(actors) else [(circle(0, 0, .1), 0.0, 0)] * 5
        rest, point = (shape, fill, 1, 0), (circle(0, 0, 2.5), COLOR, 1, 0)
        frames = [rest, rest, point] + [(p, COLOR, o, w) for p, o, w in states] + [point, rest, rest]
        # only as many points as the longest outline needs, in whole numbers on a 4x canvas
        n = max(16, min(96, int(max(length(f[0]) for f in frames) / 7)))
        d = ["M" + " ".join(f"{round(x*SCALE)} {round(y*SCALE)}" for x, y in (f[0][i_ * N // n] for i_ in range(n))) + "Z" for f in frames]
        parts = [changing("fill", [f[1] for f in frames]), changing("fill-opacity", [f"{f[2]:.2g}" for f in frames]),
                 changing("stroke-width", [f"{f[3]*SCALE:.2g}" for f in frames])]
        moving += (f'<path d="{d[0]}" fill="{parts[0][1]}" fill-opacity="{parts[1][1]}" stroke-width="{parts[2][1]}">'
                   f'{anim("d", d, EASE)}{"".join(p[0] for p in parts)}</path>')
    whole = flatten(POWERS[key])
    big = f'transform="scale({SCALE})" fill="{COLOR}" fill-rule="evenodd" d="{whole}"'
    show = lambda v: (f'<animate attributeName="opacity" dur="{DUR}s" repeatCount="indefinite" calcMode="discrete" '
                      f'keyTimes="0;.12;.93;1" values="{v}"/>')
    half = 110 * SCALE
    return (f'<article><h2>{html.escape(title)}</h2><svg viewBox="-{half} -{half} {2*half} {2*half}" role="img" aria-label="{html.escape(title)}">'
            f'<path class="still" {big}/><g class="live" stroke="{COLOR}" stroke-linejoin="round"><path stroke="none" {big}>{show("1;0;1;1")}</path>'
            f'<g opacity="0">{show("0;1;0;0")}{moving}</g></g></svg><hr><p>{html.escape(CARDS[title][1])}</p></article>')

RENDER = """
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[1];
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1860, height: 1500 } });
  const errors = [];
  page.on('console', m => m.type() === 'error' && errors.push(m.text()));
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + process.cwd() + '/' + process.argv[2]);;
  await page.waitForTimeout(300);
  for (const [i, t] of [3.3, 4.51, 5.72, 6.93, 8.14].entries()) {
    await page.evaluate(t => document.querySelectorAll('svg').forEach(s => { s.pauseAnimations(); s.setCurrentTime(t); }), t);
    await page.screenshot({ path: `${dir}/k${i}.png`, fullPage: true });
  }
  await page.setViewportSize({ width: 390, height: 700 });
  await page.reload();
  await page.waitForTimeout(400);
  const paused = await page.$$eval('svg', s => [s[0].animationsPaused(), s[s.length - 1].animationsPaused()]);
  if (paused[0] || !paused[1]) throw new Error('off-screen pause wrong: ' + paused);
  if (errors.length) throw new Error(errors[0]);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  if (!await page.$$eval('.live', g => g.every(x => getComputedStyle(x).display === 'none'))) throw new Error('reduced motion still animates');
  await b.close();
})();
"""
def build(title, name, color, scenes):
    """Write <name>.html with one card for each scene, then check it in a browser."""
    global COLOR
    COLOR = color
    STYLE = f"""body{{margin:0;padding:20px;background:#17151a;color:#f6f1e7;display:flex;flex-wrap:wrap;gap:28px;justify-content:center;font:italic 15px/1.55 Georgia,serif;text-align:center}}
    h1{{width:100%;margin:6px 0;font:400 16px Georgia,serif;text-transform:uppercase;letter-spacing:.3em}}
    article{{box-sizing:border-box;width:min(340px,100%);padding:26px 26px 30px;background:{BG};color:#3a3632;border-radius:6px;outline:1px solid {COLOR};outline-offset:-10px}}
    h2{{margin:6px 0 0;color:{COLOR};font:400 17px/1.4 Georgia,serif;text-transform:uppercase;letter-spacing:.32em;text-indent:.32em}}
    svg{{width:100%;aspect-ratio:1;margin:8px 0}}hr{{width:46px;border:0;border-top:1px solid {COLOR};margin:0 auto 12px}}p{{margin:0 8px}}
    .live{{display:none}}@media (prefers-reduced-motion:no-preference){{.live{{display:inline}}.still{{display:none}}}}"""
    # cards off the screen stop moving, to save the phone's battery and keep scrolling smooth
    PAUSE = ("<script>const seen=new IntersectionObserver(es=>es.forEach(e=>e.target[e.isIntersecting?'unpauseAnimations':'pauseAnimations']()));"
             "document.querySelectorAll('svg').forEach(s=>seen.observe(s))</script>")
    page = (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{html.escape(title)}</title><style>{STYLE}</style><h1>{html.escape(title)}</h1>'
            + "".join(card(t, s) for t, s in scenes.items()) + PAUSE)
    pathlib.Path(name + ".html").write_text(page)
    with tempfile.TemporaryDirectory() as tmp:
        out = sys.argv[1] if len(sys.argv) > 1 else tmp
        subprocess.run(["node", "-e", RENDER, out, name + ".html"], check=True)
    print(f"{len(scenes)} {name} cards ok, {len(page)/1e6:.2f} MB")
