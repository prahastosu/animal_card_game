"""Sample: the logo's own shapes turn into the power, then back. Writes morph.html (3 cards).

Every shape, in both states, is an outline with the same number of points, so any one can turn
into any other. Movement is SVG animation (no script). Run from this folder with python3 -B.
"""
import math, pathlib, random, re, subprocess, sys, tempfile
from shapely.geometry import Polygon

SOURCE = pathlib.Path("geo.py").read_text()
exec(SOURCE.split("def read_list")[0])
exec(SOURCE[SOURCE.index("def outline"):SOURCE.index("def svg(")])
random.seed(7)
N, DUR = 60, 7
# logo at rest, break apart, five moments of the effect, gather back, logo again
TIMES = [0, .14, .27, .38, .49, .60, .71, .80, .93, 1]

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

def box(x, y, w, h, turn=0):
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return even([(x + dx * c - dy * s, y + dx * s + dy * c) for dx, dy in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))])

def tri(a, b, c):
    return even([a, b, c])

def flame(x, base, w, h, lean=0):
    """A tongue of flame: round bottom, pointed top that sways by `lean`."""
    r = w / 2
    pts = [(x + r * math.cos(a), base - r + r * math.sin(a)) for a in (math.pi * i / 20 for i in range(21))]
    pts += [(x - r * .75 + lean * .25, base - h * .5), (x + lean, base - h), (x + r * .5 + lean * .45, base - h * .55)]
    return even(pts)

def arc(x, y, r, w):
    """A wave front opening to the left."""
    a = [math.radians(-55 + 110 * i / 16) for i in range(17)]
    return even([(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
                + [(x + (r - w) * math.cos(t), y + (r - w) * math.sin(t)) for t in reversed(a)])

def logo_pieces(name, color):
    """The logo's primitives, mirrored, in drawing order: (outline, colour)."""
    seen, out = set(), []
    for kind, d in POWERS[name]:
        for m in D4:
            p = outline(d, m)
            key = (kind, round(p.centroid.x), round(p.centroid.y), round(p.area))
            if key not in seen:
                seen.add(key)
                out.append((even(list(p.exterior.coords)), color if kind == "a" else BG))
    return out

# ---- the three effects: actor(k) gives (outline, colour) at moment k = 0..4 ----
def fire():
    red, orange, yellow, wood = "#c5301c", "#ef7d1a", "#ffcf33", "#5a3420"
    actors = [lambda k: (box(0, 80, 120, 15, 11), wood), lambda k: (box(0, 80, 120, 15, -11), wood)]
    tongues = [(-42,48,62), (42,48,66), (-22,64,112), (22,64,108), (0,82,158),
               (-30,38,54), (30,38,58), (-10,50,92), (13,46,84), (0,58,112),
               (-13,26,40), (14,24,38), (0,34,66)]
    for i, (x, w, h) in enumerate(tongues):
        colour = red if i < 5 else orange if i < 10 else yellow
        sway = [random.uniform(-16, 16) for _ in range(5)]
        tall = [random.uniform(.8, 1.15) for _ in range(5)]
        actors.append(lambda k, x=x, w=w, h=h, c=colour, s=sway, t=tall: (flame(x, 76, w, h * t[k], s[k]), c))
    for i in range(7):                                  # sparks climbing
        x = random.uniform(-55, 55)
        def spark(k, x=x, i=i):
            up = ((k + i * .7) % 5) / 5
            px, py = x * (1 - up * .3), 10 - up * 110
            return tri((px, py - 9), (px + 5, py), (px - 5, py)), orange if up > .5 else yellow
        actors.append(spark)
    return actors

def gravity():
    ink, pale = "#1f5fa8", "#8db2dc"
    floor = 80
    actors = [lambda k: (box(0, floor + 7, 190, 12), ink)]
    lift = [0, 62, 104, 0, 0]                           # rest, float, float higher, slam, settle
    squash = [1, 1, 1, 1.35, 1.08]
    for i, (x, size) in enumerate(((-66, 28), (-30, 20), (6, 40), (46, 24), (72, 18))):
        turn = random.uniform(-40, 40)
        def block(k, x=x, size=size, turn=turn, i=i):
            h, w = size / squash[k], size * squash[k]
            up = lift[k] * (1 - size / 110 + i % 2 * .12)
            return box(x, floor - h / 2 - up, w, h, turn if k in (1, 2) else 0), ink
        actors.append(block)
    for x in (-66, -22, 24, 68):                        # the pull, as arrows from above
        def arrow(k, x=x):
            long = [8, 8, 14, 62, 20][k]
            top = [-96, -96, -92, -74, -92][k]
            return tri((x - 9, top), (x + 9, top), (x, top + long)), ink if k == 3 else pale
        actors.append(arrow)
    for x, side in ((-84, -1), (-48, -1), (28, 1), (84, 1)):   # dust thrown up by the slam
        def dust(k, x=x, side=side):
            r = [.1, .1, .1, 9, 14][k]
            px, py = x + side * (14 if k == 4 else 0), floor - (6 if k == 3 else 16)
            return circle(px, py, r), pale
        actors.append(dust)
    return actors

def telepathy():
    ink, pale, gold = "#5b3aa0", "#b4a3da", "#f2a900"
    actors = []
    for x in (-66, 66):
        actors.append(lambda k, x=x: (circle(x, 2, 26, 30), ink))
        actors.append(lambda k, x=x: (even([(x + 36 * math.cos(math.pi + math.pi * i / 20), 82 + 40 * math.sin(math.pi + math.pi * i / 20)) for i in range(21)]), ink))
    for j in range(3):                                  # waves travelling left to right
        def wave(k, j=j):
            x = -52 + ((k * 26 + j * 30) % 90)
            return arc(x, 2, 30, 7), pale
        actors.append(wave)
    def thought(k):                                     # the idea leaves one head and lands in the other
        x = [-66, -34, 0, 36, 66][k]
        y = [0, -40, -56, -40, 0][k]
        r = [10, 13, 16, 13, 14][k]
        return tri_star(x, y, r), gold
    actors.append(thought)
    for i in range(8):                                  # it lights up in the receiving mind
        a = i * math.pi / 4
        def ray(k, a=a):
            near, far = (33, 50) if k == 4 else (6, 7)
            cx, cy = (66, 0) if k == 4 else (66, 2)
            at = lambda r, d: (cx + r * math.cos(a + d), cy + r * math.sin(a + d))
            return tri(at(near, -.16), at(far, 0), at(near, .16)), gold if k == 4 else ink
        actors.append(ray)
    return actors

def tri_star(x, y, r):
    return even([(x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 4),
                  y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 4)) for i in range(8)])

CARDS = [
    ("Fire", "fire", "#b4461f", fire(), "Create and command flame and heat, from a single spark to a wall of fire."),
    ("Gravity", "gravity", "#1f5fa8", gravity(), "Change how hard the world pulls. Things drift up, then slam down."),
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
        if i < len(actors):
            states = [actors[i](k) for k in range(5)]
        else:                                           # spare pieces tuck in behind the first one
            x = sum(p[0] for p in actors[0](0)[0]) / N
            y = sum(p[1] for p in actors[0](0)[0]) / N
            states = [(circle(x, y, .1), actors[0](0)[1])] * 5
        frames = [(shape, fill)] * 2 + states + [states[-1], (shape, fill), (shape, fill)]
        frames = frames[:len(TIMES)]
        moving += (f'<path d="{path(shape)}" fill="{fill}">{anim("d", [path(s) for s, _ in frames])}'
                   f'{anim("fill", [c for _, c in frames])}</path>')
    whole = flatten(POWERS[key])
    # at rest the clean logo shows; the loose pieces show only while things move
    show = [0, .14, .93, 1]
    cards += (f'<article style="--c:{color}"><h2>{title}</h2>'
              f'<svg viewBox="-110 -110 220 220" role="img" aria-label="{title}">'
              f'<g class="still"><path fill="{color}" fill-rule="evenodd" d="{whole}"/></g>'
              f'<g class="live"><path fill="{color}" fill-rule="evenodd" d="{whole}">{anim("opacity", ["1","0","1","1"], show, " calcMode=\'discrete\'")}</path>'
              f'<g opacity="0">{anim("opacity", ["0","1","0","0"], show, " calcMode=\'discrete\'")}{moving}</g></g></svg>'
              f'<p>{text}</p></article>')

STYLE = f"""body{{margin:0;padding:20px;background:#2a2622;display:flex;flex-wrap:wrap;gap:24px;justify-content:center;font:15px/1.45 system-ui,sans-serif}}
article{{box-sizing:border-box;width:min(340px,100%);padding:18px 20px;background:{BG};color:#222;border:6px solid var(--c);border-radius:18px}}
h2{{margin:0;color:var(--c);text-transform:uppercase;letter-spacing:.06em;font-size:19px}}svg{{width:100%;aspect-ratio:1}}p{{margin:6px 0}}
.live{{display:none}}@media (prefers-reduced-motion:no-preference){{.live{{display:inline}}.still{{display:none}}}}"""
page = (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        f'<title>Logo to power</title><style>{STYLE}</style>{cards}')
pathlib.Path("morph.html").write_text(page)

RENDER = """
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[1];
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1130, height: 470 } });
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
