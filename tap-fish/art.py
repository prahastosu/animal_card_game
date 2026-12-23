"""Cut the game's sea animals out of the cards, in their real colour forms: www/art/<species>-<form>.webp and www/animals.js. Run after changing a card."""
import colorsys
import io
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import resvg_py
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cards/groups"))
from _back import BACK  # noqa: E402
from _card import load_tree  # noqa: E402
from _group import pieces  # noqa: E402


def tint(hue, sat=1, light=0, when=lambda h, s, l: s > .15):
    """Recolour rule: colours that match `when` move to `hue` (None keeps it), with saturation multiplied and lightness shifted."""
    return lambda h, s, l: (h if hue is None else hue, min(1, s * sat), min(1, max(0, l + light))) if when(h, s, l) else (h, s, l)


ORANGE = lambda h, s, l: s > .3 and h < 50  # noqa: E731

# Card drawing: how it moves, size, its species, then optional: turn = degrees clockwise to level it, skip = drawing pieces to leave out,
# alone = keep only the biggest separate shape. A species has a name and its real-life colour forms as (how common, recolour rule).
# Only add a species or form that has this very shape and colour in nature.
OWN = (1, None)
ANIMALS = {
    "pomacentridae": ("swim", .75, {
        "Ocellaris clownfish": [OWN, (.3, tint(None, .15, -.42, ORANGE))],  # black form, northern Australia
        "Maroon clownfish": [(1, tint(352, .8, -.2, ORANGE))]}),
    "labridae": ("swim", .95, {
        "Daisy parrotfish": [OWN],
        "Blue parrotfish": [(1, tint(205, .95))],
        "Midnight parrotfish": [(1, tint(224, .9, -.2))]}),
    "lutjanidae": ("swim", .95, {
        "Red snapper": [OWN],
        "Gray snapper": [(1, tint(20, .22, -.04))]}),
    "perciformes": ("swim", .95, {"Red lionfish": [OWN, (.4, tint(None, .35, -.17, lambda h, s, l: s > .3 and l < .6))]}),  # estuary fish are almost black
    "scombridae": ("swim", 1.2, {"Bluefin tuna": [OWN]}),
    "tetraodontiformes": ("swim", .75, {"Porcupinefish": [OWN]}),
    "istiophoriformes": ("swim", 1.4, {"Sailfish": [OWN]}),
    "lophiiformes": ("swim", .95, {"Anglerfish": [OWN]}),
    "myctophiformes": ("swim", .8, {"Lanternfish": [OWN]}),
    "gadiformes": ("swim", 1, {"Atlantic cod": [OWN, (.5, tint(14, 1.6, 0, lambda h, s, l: l < .75))]}),  # red-brown from eating shellfish
    "salmoniformes": ("swim", 1.05, {"Atlantic salmon": [OWN]}, {"turn": 38}),
    "lampriformes": ("swim", 1.2, {"Giant oarfish": [OWN]}),
    "actinistia": ("swim", 1.1, {
        "African coelacanth": [OWN],
        "Indonesian coelacanth": [(1, tint(26, .95, 0, lambda h, s, l: h > 180 and l < .8))]}),
    "holocephali": ("swim", 1, {"Spotted ratfish": [OWN]}),
    "carcharhiniformes": ("swim", 1.4, {"Hammerhead shark": [OWN]}, {"turn": 25}),
    "lamniformes": ("swim", 1.5, {"Great white shark": [OWN]}, {"turn": 55}),
    "heterodontiformes": ("swim", 1.15, {"Port Jackson shark": [OWN]}),
    "orectolobiformes": ("swim", 1.7, {"Whale shark": [OWN]}, {"alone": True}),
    "squaliformes": ("swim", 1.1, {"Spiny dogfish": [OWN]}, {"skip": [2]}),
    "batoidea": ("swim", 1.3, {"Giant manta ray": [OWN, (.3, lambda h, s, l: (h, s, min(l, .32) * .75))]}, {"turn": 40}),  # black form
    "chelonioidea": ("swim", 1.05, {
        "Green turtle": [OWN],
        "Hawksbill turtle": [(1, tint(28, 1.15, 0, lambda h, s, l: s > .15 and h > 52))]}, {"turn": 45}),
    "delphinidae": ("swim", 1.3, {"Bottlenose dolphin": [OWN, (.06, lambda h, s, l: (345, .6, .5 + l * .5) if l > .12 else (h, s, l))]}),  # albino, pink
    "physeteroidea": ("swim", 1.7, {"Sperm whale": [OWN, (.06, lambda h, s, l: (40, .15, .52 + l * .48) if l > .12 else (h, s, l))]}, {"turn": -108}),  # white
    "monodontidae": ("swim", 1.4, {"Narwhal": [OWN]}, {"turn": 35, "alone": True}),
    "ziphiidae": ("swim", 1.5, {"Cuvier's beaked whale": [OWN]}),
    "sirenia": ("swim", 1.3, {"Manatee": [OWN]}),
    "phocidae": ("swim", 1.1, {"Harbour seal": [
        OWN, (.7, lambda h, s, l: (h, s, l * .6)),  # dark coat
        (.15, lambda h, s, l: (18, .5, l * .85) if l > .12 else (h, s, l))]}),  # rust-red coat, San Francisco Bay
    "sphenisciformes": ("swim", .95, {"Adélie penguin": [OWN, (.06, lambda h, s, l: (30, .3, l * .7 + .38) if l < .6 and h > 200 else (h, s, l))]}, {"skip": [5]}),  # brown mutation
    "euphausiacea": ("swim", .55, {"Antarctic krill": [OWN]}, {"alone": True}),
    "octopodiformes": ("drift", 1, {"Common octopus": [
        OWN, (.7, tint(20, .55, -.1, ORANGE)), (.4, tint(28, .5, .22, ORANGE))]}),  # it changes colour to hide
    "decapodiformes": ("swim", 1.2, {"Giant squid": [OWN]}, {"skip": [3]}),
    "nautiloidea": ("drift", .85, {"Chambered nautilus": [OWN]}),
    "scyphozoa": ("drift", .95, {
        "Lion's mane jellyfish": [OWN, (.6, tint(38, .8, .08))],
        "Blue jellyfish": [(1, tint(222, .75, .06))]}),
    "cubozoa": ("drift", .85, {"Sea wasp": [OWN]}),
    "hydrozoa": ("drift", .95, {"Man o' war": [OWN, (.5, tint(318, .9, .04))]}, {"skip": [21, 22]}),  # pink floats
    "ctenophora": ("drift", .8, {"Sea gooseberry": [OWN]}),
    "syngnathiformes": ("drift", .85, {"Common seahorse": [OWN, (.8, tint(28, .25, -.32, lambda h, s, l: s > .25))]}),  # yellow and black phases
    "lutrinae": ("drift", 1.05, {"Sea otter": [OWN]}),
    "brachyura": ("crawl", .8, {"Fiddler crab": [OWN]}),
    "achelata": ("crawl", .95, {
        "Caribbean spiny lobster": [OWN],
        "California spiny lobster": [(1, tint(4, 1, -.04, lambda h, s, l: s > .4 and l < .75))]}),
    "astacidea": ("crawl", .95, {
        "European lobster": [OWN],
        "American lobster": [
            (1, tint(24, .85, -.02, lambda h, s, l: h > 180 and l > .1)),
            (.06, tint(43, 1.6, .22, lambda h, s, l: h > 180 and l > .1)),  # yellow
            (.06, lambda h, s, l: (215, .2, .6 + l * .4) if l > .1 else (h, s, l))]}),  # white
    "caridea": ("crawl", .75, {"Pistol shrimp": [OWN]}),
    "anomura": ("crawl", .8, {"Hermit crab": [OWN]}),
    "xiphosura": ("crawl", .8, {"Horseshoe crab": [OWN]}, {"turn": 45}),
    "stomatopoda": ("crawl", .85, {"Peacock mantis shrimp": [OWN]}),
    "asteroidea": ("crawl", .65, {"Common starfish": [
        OWN, (.7, tint(282, .5, -.1, lambda h, s, l: l < .75)), (.7, tint(30, .5, .02, lambda h, s, l: l < .75))]}),  # violet, pale brown
    "ophiuroidea": ("crawl", .65, {"Common brittle star": [OWN, (.8, tint(12, 1.6, .06)), (.6, tint(44, 1.4, .1))]}),  # red, yellow
    "echinoidea": ("crawl", .65, {
        "Purple sea urchin": [OWN],
        "Red sea urchin": [(1, tint(350, 1.05, -.08))]}),
    "holothuroidea": ("crawl", .85, {"Sea apple": [OWN]}, {"alone": True}),
    "nudibranchia": ("crawl", .7, {"Blue dragon": [OWN]}, {"turn": -45}),
    # extinct: nobody knows their colours, so they stay fossil grey-brown
    "ammonoidea": ("drift", .95, {"Dactylioceras": [OWN]}),
    "trilobita": ("crawl", .75, {"Trilobite": [OWN]}, {"turn": 60}),
    "ichthyosauria": ("swim", 1.5, {"Ichthyosaurus": [OWN]}),
    "mosasauridae": ("swim", 1.7, {"Mosasaurus": [OWN]}),
    "placodermi": ("swim", 1.6, {"Dunkleosteus": [OWN]}),
    "eugeneodontida": ("swim", 1.5, {"Helicoprion": [OWN]}, {"alone": True}),
    "radiodonta": ("swim", 1.05, {"Anomalocaris": [OWN]}),
    "eurypterida": ("crawl", 1.1, {"Jaekelopterus": [OWN]}),
}
SIDE = 512


def biggest(im):
    """Keep only the largest connected shape."""
    mask = im.getchannel("A").point(lambda a: 255 if a > 40 else 0)
    best, n = 0, 0
    while box := mask.point(lambda v: 255 if v == 255 else 0).getbbox():
        n += 1
        row = mask.crop((box[0], box[1], box[2], box[1] + 1)).tobytes()
        ImageDraw.floodfill(mask, (box[0] + row.index(255), box[1]), n)
        count = mask.histogram()[n]
        if count > best:
            best, keep = count, n
    im.paste((0, 0, 0, 0), mask=mask.point(lambda v: 0 if v == keep else 255))
    return im


def recolour(art, rule):
    def swap(m):
        h, l, s = colorsys.rgb_to_hls(*(int(m[1][i:i + 2], 16) / 255 for i in (0, 2, 4)))
        h, s, l = rule(h * 360, s, l)
        return "#" + "".join(f"{round(v * 255):02x}" for v in colorsys.hls_to_rgb(h / 360, l, s))
    return re.sub(r"#([0-9a-fA-F]{6})\b", swap, art)


def cut(slug):
    """Save every form of every species in one card's drawing, and return the species."""
    move, size, species, *more = ANIMALS[slug]
    more = more[0] if more else {}
    drop = {*BACK[slug], *more.get("skip", [])}
    art = "".join(p for i, p in enumerate(pieces(slug)) if i not in drop or p.startswith(("<clipPath", "<defs")))
    rows = []
    for name, forms in species.items():
        key = re.sub(r"\W+", "-", name.lower().replace("'", "").replace("é", "e"))
        for n, (_, rule) in enumerate(forms):
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 333" width="896" height="666">{recolour(art, rule) if rule else art}</svg>'
            im = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert("RGBA")
            if more.get("alone"):
                im = biggest(im)
            im = im.rotate(-more.get("turn", 0), Image.BICUBIC, expand=True)
            im = im.crop(im.getchannel("A").getbbox())
            im.thumbnail((SIDE, SIDE), Image.LANCZOS)
            im.save(HERE / f"www/art/{key}-{n}.webp", quality=82, method=4)
        rows.append({"id": key, "name": name, "from": slug, "move": move, "size": size, "w": im.width, "h": im.height, "forms": [f[0] for f in forms]})
    return rows


if __name__ == "__main__":
    tree = load_tree()
    (HERE / "www/art").mkdir(parents=True, exist_ok=True)
    for old in (HERE / "www/art").glob("*.webp"):
        old.unlink()
    with ProcessPoolExecutor() as pool:
        rows = [row for group in pool.map(cut, ANIMALS) for row in group]
    for row in rows:
        if tree[row["from"]]["extinct"]:
            row["extinct"] = True
    assert len({r["id"] for r in rows}) == len(rows), "two species share a name"
    (HERE / "www/animals.js").write_text("// Made by art.py\nconst ANIMALS = [\n" + "".join(f"  {json.dumps(r, ensure_ascii=False)},\n" for r in rows) + "];\n", encoding="utf-8")
    print(f"{len(rows)} species, {sum('extinct' in r for r in rows)} extinct, {sum(len(r['forms']) for r in rows)} pictures, "
          f"{sum(p.stat().st_size for p in (HERE / 'www/art').glob('*.webp')) / 1e6:.1f} MB")
