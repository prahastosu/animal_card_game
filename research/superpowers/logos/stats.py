"""Spider-chart scores for powers, and the gap between each chart and its abilities. Writes stats.html.

The scores are judgment calls, not measurements. Edit SCORES and run: python3 -B stats.py && python3 -B all.py
"""
import html, math, pathlib, re

AXES = ["Offense", "Defense", "Mobility", "Control", "Information", "Support"]
# power: six axis scores 1-10, versatility, ceiling, then one axis letter per ability in abilities.md order
SCORES = {
    "Fire":               ([9, 4, 4, 6, 2, 4], 6, 9, "OODDIOOOC"),
    "Cold":               ([6, 6, 2, 9, 2, 4], 6, 8, "COCCSDCCS"),
    "Water":              ([7, 6, 6, 8, 3, 8], 8, 10, "OCOCSMSC"),
    "Air":                ([6, 5, 8, 7, 4, 4], 8, 9, "OCOODSCD"),
    "Earth":              ([8, 10, 3, 8, 4, 6], 7, 10, "DOCODOCCM"),
    "Metal":              ([8, 8, 4, 6, 2, 7], 8, 8, "SSOOCDCS"),
    "Plants":             ([6, 6, 3, 8, 4, 8], 8, 8, "CDODSIOO"),
    "Fungi":              ([7, 6, 2, 9, 6, 5], 8, 9, "CMISSOIDCODC"),
    "Fibre":              ([4, 5, 8, 9, 3, 6], 8, 6, "CMCCCSIM"),
    "Ink and paint":      ([2, 3, 1, 4, 6, 5], 5, 3, "DCIISSCI"),
    "Oil and wax":        ([4, 4, 2, 7, 2, 5], 5, 4, "CCSCSDSD"),
    "Plastic and rubber": ([4, 6, 5, 5, 1, 8], 8, 5, "OCDMSODS"),
    "Food":               ([2, 2, 1, 4, 2, 9], 5, 4, "SSSSCCSO"),
    "Acid":               ([9, 2, 2, 5, 2, 3], 4, 6, "OCSSCDOO"),
    "Scent":              ([2, 2, 1, 6, 8, 4], 5, 3, "OCDCISIC"),
}

here = pathlib.Path(__file__).parent
ABILITIES = {p: a.split(" · ") for p, a in re.findall(r"^- \*\*(.+?)\*\*: (.+)$", (here / "../abilities.md").read_text(), re.M)}

def wanted(score):
    """A score out of 10 asks for half as many abilities, at least one."""
    return (score + 1) // 2

def radar(scores):
    """A six-axis chart as inline SVG, in the colour of whatever contains it."""
    def at(i, r):
        u = math.radians(i * 60 - 90)
        return f"{r * math.cos(u):.1f},{r * math.sin(u):.1f}"
    rings = "".join(f'<polygon points="{" ".join(at(i, 14 * n) for i in range(6))}" fill="none" stroke="#3a3632" stroke-opacity=".18"/>' for n in range(1, 6))
    spokes = "".join(f'<path d="M0,0L{at(i, 70)}" stroke="#3a3632" stroke-opacity=".18"/>' for i in range(6))
    shape = f'<polygon points="{" ".join(at(i, 7 * v) for i, v in enumerate(scores))}" fill="currentColor" fill-opacity=".25" stroke="currentColor" stroke-width="2"/>'
    labels = "".join(f'<text x="{at(i, 84).split(",")[0]}" y="{float(at(i, 84).split(",")[1]) + 3:.1f}" text-anchor="{["middle", "start", "start", "middle", "end", "end"][i]}">{axis} {v}</text>'
                     for i, (axis, v) in enumerate(zip(AXES, scores)))
    return (f'<svg class="radar" viewBox="-160 -100 320 200" role="img" aria-label="{", ".join(f"{a} {v} of 10" for a, v in zip(AXES, scores))}">'
            f'{rings}{spokes}{shape}<g font-size="11" fill="#17151a">{labels}</g></svg>')

def chart(power):
    scores, versatility, ceiling, tags = SCORES[power]
    names = ABILITIES[power]
    assert len(tags) == len(names), (power, len(tags), len(names))
    assert len(scores) == 6 and all(1 <= v <= 10 for v in scores + [versatility, ceiling]), power
    have = [sum(t == axis[0] for t in tags) for axis in AXES]
    assert sum(have) == len(tags), (power, "unknown axis letter")
    missing = ", ".join(f"{wanted(s) - h} {a}" for a, s, h in zip(AXES, scores, have) if wanted(s) > h)
    return {"radar": radar(scores), "tags": [next(a for a in AXES if a[0] == t) for t in tags],
            "extra": f"Versatility {versatility}/10 · Ceiling {ceiling}/10", "missing": "To add: " + (missing or "nothing")}

CHARTS = {power: chart(power) for power in SCORES}

if __name__ == "__main__":
    cards = "".join(f'<article><h2>{html.escape(p)}</h2>{c["radar"]}<p>{c["extra"]}</p><p><b>{c["missing"]}</b></p></article>' for p, c in CHARTS.items())
    (here / "stats.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Power charts</title>'
        '<style>body{margin:0;padding:16px;background:#17151a;color:#f6f1e7;display:flex;flex-wrap:wrap;gap:16px;justify-content:center;font:14px/1.5 Georgia,serif;text-align:center}'
        'h1{width:100%;margin:0;font-weight:400;font-size:18px}body>p{width:100%;margin:0}article{width:min(360px,100%);background:#f6f1e7;color:#17151a;border-radius:8px;padding:10px 0}'
        'h2{margin:0;font-weight:400;color:#a63d1c}.radar{width:100%;aspect-ratio:8/5;color:#a63d1c}article p{margin:2px 10px}</style>'
        f'<h1>Elements: power charts</h1><p>Scores 1 to 10 are judgment calls. Each axis wants one ability for every 2 points; “To add” is what is still missing.</p>{cards}')
    total = sum(max(0, wanted(s) - sum(t == a[0] for t in SCORES[p][3])) for p in SCORES for a, s in zip(AXES, SCORES[p][0]))
    print(f"{len(CHARTS)} charts ok, {total} abilities missing")
