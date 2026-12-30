"""Spider-chart scores for powers, and the gap between each chart and its abilities. Writes stats.html.

The scores are judgment calls, not measurements. Edit SCORES and run: python3 -B stats.py && python3 -B all.py
"""
import html, math, pathlib, re

AXES = ["Offense", "Defense", "Mobility", "Control", "Information", "Support"]
# power: six axis scores 1-10, versatility, ceiling, then one axis letter per ability in abilities.md order
SCORES = {
    "Fire":               ([10, 6, 5, 8, 4, 4], 6, 9, "OODDIOOOC"),
    "Cold":               ([8, 8, 2, 10, 2, 5], 6, 9, "COCCSDCCS"),
    "Water":              ([9, 7, 6, 10, 4, 8], 9, 10, "OCOCSMSC"),
    "Air":                ([9, 7, 9, 8, 5, 5], 8, 10, "OCOODSCD"),
    "Earth":              ([10, 10, 4, 9, 6, 6], 7, 10, "DOCODOCCM"),
    "Metal":              ([10, 9, 5, 9, 3, 8], 8, 9, "SSOOCDCS"),
    "Plants":             ([7, 8, 3, 9, 8, 8], 8, 9, "CDODSIOO"),
    "Fungi":              ([8, 7, 3, 9, 7, 5], 8, 9, "CMISSOIDCODC"),
    "Fibre":              ([6, 6, 8, 10, 4, 6], 8, 7, "CMCCCSIM"),
    "Ink and paint":      ([7, 5, 5, 7, 6, 7], 9, 9, "DCIISSCI"),
    "Oil and wax":        ([5, 6, 2, 9, 3, 6], 6, 7, "CCSCSDSD"),
    "Plastic and rubber": ([6, 8, 5, 9, 1, 7], 7, 8, "OCDMSODS"),
    "Food":               ([7, 3, 1, 7, 3, 10], 5, 10, "SSSSCCSO"),
    "Acid":               ([10, 3, 2, 7, 2, 3], 4, 9, "OCSSCDOO"),
    "Scent":              ([4, 3, 1, 9, 8, 6], 5, 8, "OCDCISIC"),
}

# power: (basic use, strongest version, what still beats it)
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

# the same axes, versatility and ceiling for the Basic use alone
BASIC = {
    "Fire": [6,2,2,3,1,3,3,4], "Cold": [3,3,1,5,1,3,3,3], "Water": [3,2,2,4,1,5,4,4], "Air": [3,3,4,4,2,2,4,4],
    "Earth": [4,5,1,3,2,3,3,4], "Metal": [4,4,1,3,1,4,4,4], "Plants": [2,3,2,5,2,4,4,4], "Fungi": [2,1,1,2,2,3,3,2],
    "Fibre": [2,2,5,6,2,4,5,3], "Ink and paint": [1,1,1,2,3,3,3,2], "Oil and wax": [1,2,1,4,1,3,3,2],
    "Plastic and rubber": [2,3,3,4,1,5,5,3], "Food": [1,1,1,1,1,6,2,2], "Acid": [5,1,1,2,1,2,2,3], "Scent": [1,1,1,2,4,2,2,2],
}

here = pathlib.Path(__file__).parent
ABILITIES = {p: a.split(" · ") for p, a in re.findall(r"^- \*\*(.+?)\*\*: (.+)$", (here / "../abilities.md").read_text(), re.M)}

def wanted(score):
    """A score out of 10 asks for half as many abilities, at least one."""
    return (score + 1) // 2

def radar(basic, scores):
    """Basic (solid) and Strongest (dashed) on one six-axis chart as inline SVG, in the colour of whatever contains it."""
    def at(i, r):
        u = math.radians(i * 60 - 90)
        return f"{r * math.cos(u):.1f},{r * math.sin(u):.1f}"
    rings = "".join(f'<polygon points="{" ".join(at(i, 14 * n) for i in range(6))}" fill="none" stroke="#3a3632" stroke-opacity=".18"/>' for n in range(1, 6))
    spokes = "".join(f'<path d="M0,0L{at(i, 70)}" stroke="#3a3632" stroke-opacity=".18"/>' for i in range(6))
    shape = f'<polygon points="{" ".join(at(i, 7 * v) for i, v in enumerate(basic))}" fill="currentColor" fill-opacity=".25" stroke="currentColor" stroke-width="2"/>'
    shape += f'<polygon points="{" ".join(at(i, 7 * v) for i, v in enumerate(scores))}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="4 3"/>'
    labels = "".join(f'<text x="{at(i, 84).split(",")[0]}" y="{float(at(i, 84).split(",")[1]) + 3:.1f}" text-anchor="{["middle", "start", "start", "middle", "end", "end"][i]}">{axis} {basic[i]}→{v}</text>'
                     for i, (axis, v) in enumerate(zip(AXES, scores)))
    spoken = ", ".join(f"{a} {b} basic, {v} strongest" for a, b, v in zip(AXES, basic, scores))
    return (f'<svg class="radar" viewBox="-175 -100 350 200" role="img" aria-label="Scores out of 10: {spoken}">'
            f'{rings}{spokes}{shape}<g font-size="11" fill="#17151a">{labels}</g></svg>')

def chart(power):
    scores, versatility, ceiling, tags = SCORES[power]
    names = ABILITIES[power]
    assert len(tags) == len(names), (power, len(tags), len(names))
    assert len(scores) == 6 and all(1 <= v <= 10 for v in scores + [versatility, ceiling]), power
    *low, low_versatility, low_ceiling = BASIC[power]
    assert len(low) == 6 and all(1 <= b <= v for b, v in zip(BASIC[power], scores + [versatility, ceiling])), (power, "Basic above Strongest")
    have = [sum(t == axis[0] for t in tags) for axis in AXES]
    assert sum(have) == len(tags), (power, "unknown axis letter")
    missing = ", ".join(f"{wanted(s) - h} {a}" for a, s, h in zip(AXES, scores, have) if wanted(s) > h)
    basic, strongest, counter = FORMS[power]
    return {"forms": [["Basic", basic], ["Strongest", strongest], ["Beaten by", counter]], "radar": radar(low, scores), "tags": [next(a for a in AXES if a[0] == t) for t in tags],
            "extra": f"Solid: Basic · Dashed: Strongest · Versatility {low_versatility}→{versatility} · Ceiling {low_ceiling}→{ceiling}", "missing": "To add: " + (missing or "nothing")}

CHARTS = {power: chart(power) for power in SCORES}

if __name__ == "__main__":
    cards = "".join(f'<article><h2>{html.escape(p)}</h2>{c["radar"]}<p>{c["extra"]}</p><p><b>{c["missing"]}</b></p></article>' for p, c in CHARTS.items())
    (here / "stats.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Power charts</title>'
        '<style>body{margin:0;padding:16px;background:#17151a;color:#f6f1e7;display:flex;flex-wrap:wrap;gap:16px;justify-content:center;font:14px/1.5 Georgia,serif;text-align:center}'
        'h1{width:100%;margin:0;font-weight:400;font-size:18px}body>p{width:100%;margin:0}article{width:min(360px,100%);background:#f6f1e7;color:#17151a;border-radius:8px;padding:10px 0}'
        'h2{margin:0;font-weight:400;color:#a63d1c}.radar{width:100%;aspect-ratio:7/4;color:#a63d1c}article p{margin:2px 10px}</style>'
        f'<h1>Elements: power charts</h1><p>Scores 1 to 10 are judgment calls: Basic (solid) to Strongest (dashed). Each axis wants one ability for every 2 points; “To add” is what is still missing.</p>{cards}')
    total = sum(max(0, wanted(s) - sum(t == a[0] for t in SCORES[p][3])) for p in SCORES for a, s in zip(AXES, SCORES[p][0]))
    print(f"{len(CHARTS)} charts ok, {total} abilities missing")
