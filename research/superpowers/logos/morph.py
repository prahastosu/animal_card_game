"""Sample: the logo draws into a point, opens into the power, then returns. Writes morph.html (3 cards).

Every shape, in every state, is an outline with the same number of points, so any one can turn
into any other. One colour per card. Movement is SVG animation (no script). Run with python3 -B.
"""
import math, pathlib, random, re, subprocess, sys, tempfile
from shapely.geometry import Polygon

SOURCE = pathlib.Path("geo.py").read_text()
exec(SOURCE.split("def read_list")[0])
exec(SOURCE[SOURCE.index("def outline"):SOURCE.index("def svg(")])
random.seed(7)
N, DUR = 150, 11
# rest, rest, one point, five moments of the effect, one point, rest, rest
TIMES = [0, .12, .2, .3, .41, .52, .63, .74, .84, .93, 1]

# ---- outlines -------------------------------------------------------------
def even(pts):
    """N points evenly round an outline, one winding, starting at the top: no twisting mid-change."""
    ring = Polygon(pts).exterior
    if not ring.is_ccw:
        ring = type(ring)(list(ring.coords)[::-1])
    got = [(p.x, p.y) for p in (ring.interpolate(i / N, normalized=True) for i in range(N))]
    cx, cy = sum(x for x, _ in got) / N, sum(y for _, y in got) / N
    first = min(range(N), key=lambda i: abs(math.atan2(got[i][1] - cy, got[i][0] - cx) + math.pi / 2))
    return got[first:] + got[:first]

def path(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"

def circle(x, y, r, ry=None):
    return even([(x + r * math.cos(a / 40 * 2 * math.pi), y + (ry or r) * math.sin(a / 40 * 2 * math.pi)) for a in range(40)])

def diamond(x, y, r, tall=1.0):
    return even([(x, y - r * tall), (x + r, y), (x, y + r * tall), (x - r, y)])

def flame(x, base, w, h, sway=0.0):
    """A slender S-curved tongue with a soft round foot and a fine tip."""
    def side(sign):
        pts = []
        for i in range(31):
            t = i / 30
            half = w / 2 * (t ** .45) * (1 - t) ** 1.2 / .38
            pts.append((x + sway * math.sin(t * math.pi * 1.5) * t + sign * half, base - h * t))
        return pts
    return even(side(1) + side(-1)[::-1][1:-1])

def logo_pieces(name, color):
    """The logo's primitives, mirrored, in drawing order: (outline, colour)."""
    seen, out = set(), []
    for kind, d in POWERS[name]:
        for m in D4:
            p = outline(d, m)
            if p.is_empty:                              # a flat shape draws nothing
                continue
            key = (kind, round(p.centroid.x), round(p.centroid.y), round(p.area))
            if key not in seen:
                seen.add(key)
                out.append((even(list(p.exterior.coords)), color if kind == "a" else BG))
    return out

# ---- the three effects: actor(k) gives (outline, fill opacity, line width) at moment k = 0..4 ----
def fire():
    breath = [.92, 1.04, .96, 1.08, 1.0]
    bend = [1, -.5, .8, -.9, .4]
    actors = []
    for w, h, a, lean in ((96, 176, .16, 9), (74, 148, .24, -11), (54, 122, .38, 10), (36, 94, .62, -8), (20, 62, 1.0, 6)):
        actors.append(lambda k, w=w, h=h, a=a, lean=lean: (flame(0, 80, w, h * breath[k], lean * bend[k]), a, 0))
    for x, w, h in ((30, 24, 98), (46, 16, 66), (59, 10, 40)):          # mirrored pairs keep it poised
        for sign in (1, -1):
            def tongue(k, x=x, w=w, h=h, sign=sign):
                return flame(sign * x, 80, w, h * breath[(k + x) % 5], sign * 9 * bend[k]), .1, .9
            actors.append(tongue)
    for i, (x, y) in enumerate(((8, 0), (24, 1.7), (40, 3.1), (15, 4.2), (54, 2.4))):
        for sign in (1, -1):
            def ember(k, x=x, y=y, sign=sign):
                up = ((k + y) % 5) / 5
                return diamond(sign * (x + up * 10), -30 - up * 72, 3.2 * (1 - up) + .6, 1.8), 1.0, 0
            actors.append(ember)
    return actors

def gravity():
    sink = [.25, .65, 1.0, 1.0, .7]
    depth = lambda u, k: -34 + sink[k] * u ** 2.2 * 100          # u: 0 at the rim, 1 at the centre
    wide = lambda u: 92 * (1 - u) ** 1.15 + 7
    actors = []
    for i in range(9):                                          # the fabric bending into a well
        u = i / 9
        actors.append(lambda k, u=u: (circle(0, depth(u, k), wide(u), wide(u) * .27), 0.0, .9))
    actors.append(lambda k: (circle(0, depth(.88, k) - 8, [9, 12, 16, 17, 13][k]), 1.0, 0))
    for i in range(10):                                         # small things spiralling in
        def mote(k, i=i):
            u = (k * .17 + i * .1) % .85
            a = i * 2.4 + k * 1.05
            return circle(wide(u) * math.cos(a), depth(u, k) + wide(u) * .27 * math.sin(a), 3.4 - u * 2), 1.0, 0
        actors.append(mote)
    return actors

def telepathy():
    actors = []
    for side, x in ((0, -58), (1, 58)):
        for j, r in enumerate((31, 22, 13)):                    # two minds; rings swell as each speaks or hears
            def ring_(k, x=x, r=r, j=j, side=side):
                swell = max(0, 1 - abs(k - (side * 4)) / 1.6) if True else 0
                return circle(x, 0, r + swell * (4 - j)), 0.0, .7 + swell * 1.3
            actors.append(ring_)
        actors.append(lambda k, x=x, side=side: (circle(x, 0, 6 if k == side * 4 else 3.5), 1.0, 0))
    for side, x in ((1, -58), (-1, 58)):                        # a fine profile round each mind, facing the other
        face = [(-20, 66), (-19, 44), (-32, 30), (-40, 10), (-41, -10), (-33, -30), (-16, -42), (6, -44), (24, -36),
                (35, -20), (37, -6), (46, 11), (37, 15), (38, 22), (34, 26), (36, 32), (30, 44), (14, 44), (13, 66)]
        ends = [face[0]] + face + [face[-1]]                     # Catmull-Rom: a smooth curve through the points
        smooth = [tuple(.5 * (2*b[n] + (c[n]-a[n])*t + (2*a[n]-5*b[n]+4*c[n]-d[n])*t*t + (3*b[n]-a[n]-3*c[n]+d[n])*t**3) for n in (0, 1))
                  for a, b, c, d in zip(ends, ends[1:], ends[2:], ends[3:]) for t in (i / 6 for i in range(6))] + [face[-1]]
        line = [(x + side * px, py) for px, py in smooth]
        # out along the profile and back a hair inside it, so it stays an open line, not a filled head
        ribbon = line + [(px, py + .7) for px, py in reversed(line)]
        actors.append(lambda k, r=even(ribbon): (r, .7, .3))
    for j in range(4):                                          # threads of thought between them
        def thread(k, j=j):
            swing = 17 * math.sin(k * .9 + j * 1.6)
            line = [(-27 + 54 * i / 24, swing * math.sin(math.pi * i / 24) * math.sin(2 * math.pi * i / 24 + j)) for i in range(25)]
            return even(line + [(x, y + 1.6) for x, y in reversed(line)]), .75, 0
        actors.append(thread)
    def thought(k):
        return diamond([-58, -27, 0, 27, 58][k], [0, -22, -30, -22, 0][k], [5, 7, 9, 7, 5][k], 1.5), 1.0, 0
    actors.append(thought)
    return actors

CARDS = [
    ("Fire", "fire", "#a63d1c", fire(), "Create and command flame and heat, from a single spark to a wall of fire."),
    ("Gravity", "gravity", "#1f5fa8", gravity(), "Change how hard the world pulls."),
    ("Telepathy", "telepathy", "#5b3aa0", telepathy(), "Read and send thoughts without a word."),
]

def anim(attr, values, times=TIMES, mode=""):
    return (f'<animate attributeName="{attr}" dur="{DUR}s" repeatCount="indefinite"{mode} '
            f'keyTimes="{";".join(f"{t:g}" for t in times)}" values="{";".join(values)}"/>')

cards = ""
for title, key, color, actors, text in CARDS:
    source = logo_pieces(key, color)
    moving = ""
    for i in range(max(len(source), len(actors))):
        shape, fill = source[i % len(source)]
        states = [actors[i](k) for k in range(5)] if i < len(actors) else [(circle(0, 0, .1), 0.0, 0)] * 5
        rest, point = (shape, fill, 1, 0), (circle(0, 0, 2.5), color, 1, 0)
        frames = [rest, rest, point] + [(p, color, a, w) for p, a, w in states] + [point, rest, rest]
        ease = f" calcMode='spline' keySplines='{';'.join(['.45 0 .25 1'] * (len(TIMES) - 1))}'"
        moving += (f'<path d="{path(shape)}" fill="{fill}" stroke="{color}" stroke-width="0">'
                   f'{anim("d", [path(f[0]) for f in frames], mode=ease)}{anim("fill", [f[1] for f in frames], mode=ease)}'
                   f'{anim("fill-opacity", [f"{f[2]:g}" for f in frames], mode=ease)}{anim("stroke-width", [f"{f[3]:.2g}" for f in frames], mode=ease)}</path>')
    whole = flatten(POWERS[key])
    # at rest the clean logo shows; the loose pieces show only while things move
    show = [0, .12, .93, 1]
    cards += (f'<article style="--c:{color}"><h2>{title}</h2>'
              f'<svg viewBox="-110 -110 220 220" role="img" aria-label="{title}">'
              f'<g class="still"><path fill="{color}" fill-rule="evenodd" d="{whole}"/></g>'
              f'<g class="live"><path fill="{color}" fill-rule="evenodd" d="{whole}">{anim("opacity", ["1","0","1","1"], show, " calcMode=\'discrete\'")}</path>'
              f'<g opacity="0">{anim("opacity", ["0","1","0","0"], show, " calcMode=\'discrete\'")}{moving}</g></g></svg>'
              f'<hr><p>{text}</p></article>')

STYLE = f"""body{{margin:0;padding:20px;background:#17151a;display:flex;flex-wrap:wrap;gap:28px;justify-content:center;font:italic 15px/1.55 Georgia,serif;text-align:center}}
article{{box-sizing:border-box;width:min(340px,100%);padding:26px 26px 30px;background:{BG};color:#3a3632;border-radius:6px;outline:1px solid var(--c);outline-offset:-10px}}
h2{{margin:6px 0 0;color:var(--c);font:400 17px/1.4 Georgia,serif;text-transform:uppercase;letter-spacing:.42em;text-indent:.42em}}
svg{{width:100%;aspect-ratio:1;margin:8px 0}}hr{{width:46px;border:0;border-top:1px solid var(--c);margin:0 auto 12px}}p{{margin:0 8px}}
.live{{display:none}}@media (prefers-reduced-motion:no-preference){{.live{{display:inline}}.still{{display:none}}}}"""
page = (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        f'<title>Logo to power</title><style>{STYLE}</style>{cards}')
pathlib.Path("morph.html").write_text(page)

RENDER = """
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[1];
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1130, height: 520 } });
  const errors = [];
  page.on('console', m => m.type() === 'error' && errors.push(m.text()));
  await page.goto('file://' + process.cwd() + '/morph.html');
  for (const [i, t] of [0.5, 2.2, 3.4, 4.2, 5.0, 6.0].entries()) {
    await page.evaluate(t => document.querySelectorAll('svg').forEach(s => { s.pauseAnimations(); s.setCurrentTime(t); }), t);
    await page.screenshot({ path: `${dir}/f${i}.png` });
  }
  if (errors.length) throw new Error(errors[0]);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  const hidden = await page.$$eval('.live', g => g.every(x => getComputedStyle(x).display === 'none'));
  if (!hidden) throw new Error('reduced motion still animates');
  await b.close();
})();
"""
with tempfile.TemporaryDirectory() as tmp:
    out = sys.argv[1] if len(sys.argv) > 1 else tmp
    subprocess.run(["node", "-e", RENDER, out], check=True)
print("3 morph cards ok")
