"""Basic and Strongest spider charts for every power, from scores.txt. Writes stats.html.

The scores are judgment calls, not measurements. Edit scores.txt and run: python3 -B stats.py && python3 -B all.py
"""
import html, math, pathlib, re

AXES = ["Offense", "Defense", "Mobility", "Control", "Information", "Support"]
# Elements only: (basic use, strongest version, what still beats it)
FORMS = {
    "Fire": ("Throw and shape flame.", "Living fire that spreads by itself and spares only who you choose.", "No air"),
    "Cold": ("Freeze things.", "Total stillness: everything in a district stops moving.", "It slowly freezes you too"),
    "Water": ("Move water.", "Command all water, including the water inside a whole crowd.", "You must see them"),
    "Air": ("Make wind.", "Own the sky: raise hurricanes, take a city's breath.", "Sealed shelters"),
    "Earth": ("Move rock.", "Break the land: quakes that split cities and raise mountains.", "You must touch the ground"),
    "Metal": ("Bend metal.", "Every metal in a city obeys: cars, bridges, weapons.", "Wood and stone"),
    "Plants": ("Grow vines.", "A forest swallows a city overnight, and you see through it.", "Fire and drought"),
    "Fungi": ("Grow spores and mushrooms.", "A cordyceps army that grows with every victim.", "Fire, or early medicine"),
    "Fibre": ("Shoot and weave thread.", "Move anyone by their clothes.", "Bare skin"),
    "Ink and paint": ("Move pigment.", "Anything you paint comes alive, at any size.", "Water"),
    "Oil and wax": ("Make things slip or seal.", "Seal a crowd in wax, alive but frozen, and walk their copies.", "Heat"),
    "Plastic and rubber": ("Bounce and wrap.", "Flood a city with swelling rubber that traps everyone.", "Blades and fire"),
    "Food": ("Make and fix meals.", "Feed or starve a nation by multiplying or rotting all food.", "Hidden sealed stores"),
    "Acid": ("Dissolve things.", "An acid storm that eats only what you choose.", "Glass"),
    "Scent": ("Make smells.", "A whole city feels one emotion.", "Masks"),
}

here = pathlib.Path(__file__).parent

def radar(basic, strongest):
    """Basic (solid) and Strongest (dashed) on one six-axis chart as inline SVG, in the colour of whatever contains it."""
    def at(i, r):
        u = math.radians(i * 60 - 90)
        return f"{r * math.cos(u):.1f},{r * math.sin(u):.1f}"
    def shape(values, style):
        return f'<polygon points="{" ".join(at(i, 7 * v) for i, v in enumerate(values))}" stroke="currentColor" {style}/>'
    rings = "".join(f'<polygon points="{" ".join(at(i, 14 * n) for i in range(6))}" fill="none" stroke="#3a3632" stroke-opacity=".18"/>' for n in range(1, 6))
    spokes = "".join(f'<path d="M0,0L{at(i, 70)}" stroke="#3a3632" stroke-opacity=".18"/>' for i in range(6))
    labels = "".join(f'<text x="{at(i, 84).split(",")[0]}" y="{float(at(i, 84).split(",")[1]) + 3:.1f}" text-anchor="{["middle", "start", "start", "middle", "end", "end"][i]}">{axis} {basic[i]}→{v}</text>'
                     for i, (axis, v) in enumerate(zip(AXES, strongest)))
    spoken = ", ".join(f"{a} {b} basic, {v} strongest" for a, b, v in zip(AXES, basic, strongest))
    return (f'<svg class="radar" viewBox="-175 -100 350 200" role="img" aria-label="Scores out of 10: {spoken}">{rings}{spokes}'
            f'{shape(basic, "fill=\'currentColor\' fill-opacity=\'.25\' stroke-width=\'2\'")}{shape(strongest, "fill=\'none\' stroke-width=\'1.5\' stroke-dasharray=\'4 3\'")}'
            f'<g font-size="11" fill="#17151a">{labels}</g></svg>')

def chart(power, line):
    basic, strongest = ([int(n) for n in half.split()] for half in line.split("/"))
    assert len(basic) == len(strongest) == 8 and all(1 <= b <= s <= 10 for b, s in zip(basic, strongest)), (power, "bad scores")
    forms = [list(pair) for pair in zip(("Basic", "Strongest", "Beaten by"), FORMS[power])] if power in FORMS else []
    return {"forms": forms, "radar": radar(basic[:6], strongest[:6]),
            "extra": f"Solid: Basic · Dashed: Strongest · Versatility {basic[6]}→{strongest[6]} · Ceiling {basic[7]}→{strongest[7]}"}

md = (here / "../superpowers.md").read_text()
rows = re.findall(r"^([^#\n][^:]*): (.+)$", (here / "scores.txt").read_text(), re.M)
assert [p for p, _ in rows] == re.findall(r"^- \*\*(.+?)\*\*:", md, re.M), "scores.txt and superpowers.md differ"
CHARTS = {power: chart(power, line) for power, line in rows}

if __name__ == "__main__":
    colors = [re.search(r"h2\{margin:6px 0 0;color:(#\w+)", (here / f"{n}.html").read_text())[1]
              for n in "elements forces enhancement transformation life mind senses travel creation soul powers fate umbrella".split()]
    groups = [(title, re.findall(r"^- \*\*(.+?)\*\*:", body, re.M)) for title, body in
              (part.split("\n", 1) for part in re.split(r"^## ", md, flags=re.M)[1:])]
    groups = [(re.sub(r" \(.*\)", "", title), powers) for title, powers in groups if powers]
    assert len(groups) == len(colors), [t for t, _ in groups]
    nav = "".join(f'<a href="#g{i}">{html.escape(t)}</a>' for i, (t, _) in enumerate(groups))
    body = "".join(f'<h2 id="g{i}">{html.escape(title)}</h2>' + "".join(
        f'<article style="color:{colors[i]}"><h3>{html.escape(p)}</h3>{CHARTS[p]["radar"]}<p>{CHARTS[p]["extra"]}</p></article>' for p in powers)
        for i, (title, powers) in enumerate(groups))
    (here / "stats.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Power charts</title>'
        '<style>body{margin:0;padding:16px;background:#17151a;color:#f6f1e7;display:flex;flex-wrap:wrap;gap:16px;justify-content:center;font:14px/1.5 Georgia,serif;text-align:center}'
        'h1,h2,nav,body>p{width:100%;margin:0;font-weight:400}h1{font-size:18px}h2{font-size:16px;margin-top:12px}nav a{display:inline-block;color:inherit;padding:8px}'
        'article{width:min(360px,100%);background:#f6f1e7;border-radius:8px;padding:10px 0;content-visibility:auto;contain-intrinsic-size:auto 300px}'
        'h3{margin:0;font-weight:400}.radar{width:100%;aspect-ratio:7/4}article p{margin:2px 10px;color:#17151a;font-size:12px}</style>'
        f'<h1>Power charts · {len(CHARTS)}</h1><p>Scores 1 to 10 are judgment calls: Basic (solid) to Strongest (dashed).</p><nav>{nav}</nav>{body}')
    print(f"{len(CHARTS)} charts ok")
