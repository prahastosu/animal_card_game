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

from draw import DRAWN  # noqa: E402
from draw_sea import SEA  # noqa: E402


def tint(hue, sat=1, light=0, when=lambda h, s, l: s > .15):
    """Recolour rule: colours that match `when` move to `hue` (None keeps it), with saturation multiplied and lightness shifted."""
    return lambda h, s, l: (h if hue is None else hue, min(1, s * sat), min(1, max(0, l + light))) if when(h, s, l) else (h, s, l)


ORANGE = lambda h, s, l: s > .3 and h < 50  # noqa: E731

# Card drawing, or drawing in draw.py: how it moves, its species, then optional: turn = degrees clockwise to level it, skip = drawing pieces to leave out,
# alone = keep only the biggest separate shape. A species has a name, the usual length in metres of a grown one (all that the picture shows,
# tail, arms and tentacles included), and its real-life colour forms as (how common, recolour rule).
# Only add a species or form that has this very shape and colour in nature.
OWN = (1, None)
ANIMALS = {
    "pomacentridae": ("swim", {
        "Ocellaris clownfish": (0.11, [OWN, (.3, tint(None, .15, -.42, ORANGE))]),  # black form, northern Australia
        "Maroon clownfish": (0.16, [(1, tint(352, .8, -.2, ORANGE))])}),
    "labridae": ("swim", {
        "Daisy parrotfish": (0.4, [OWN]),
        "Blue parrotfish": (0.9, [(1, tint(205, .95))]),
        "Midnight parrotfish": (0.8, [(1, tint(224, .9, -.2))])}),
    "lutjanidae": ("swim", {
        "Red snapper": (0.8, [OWN]),
        "Gray snapper": (0.5, [(1, tint(20, .22, -.04))])}),
    "perciformes": ("swim", {"Red lionfish": (0.38, [OWN, (.4, tint(None, .35, -.17, lambda h, s, l: s > .3 and l < .6))])}),  # estuary fish are almost black
    # coral reef fish drawn for the game, see draw.py
    "blue-tang": ("swim", {"Blue tang": (0.25, [OWN])}),
    "yellow-tang": ("swim", {"Yellow tang": (0.18, [OWN])}),
    "powder-blue-tang": ("swim", {"Powder blue tang": (0.23, [OWN])}),
    "moorish-idol": ("swim", {"Moorish idol": (0.22, [OWN])}),
    "copperband-butterflyfish": ("swim", {"Copperband butterflyfish": (0.18, [OWN])}),
    "raccoon-butterflyfish": ("swim", {"Raccoon butterflyfish": (0.2, [OWN])}),
    "emperor-angelfish": ("swim", {"Emperor angelfish": (0.35, [OWN])}),
    "royal-angelfish": ("swim", {"Royal angelfish": (0.22, [OWN])}),
    "clown-triggerfish": ("swim", {"Clown triggerfish": (0.45, [OWN])}),
    "picasso-triggerfish": ("swim", {"Picasso triggerfish": (0.25, [OWN])}),
    "banggai-cardinalfish": ("swim", {"Banggai cardinalfish": (0.08, [OWN])}),
    "mandarinfish": ("swim", {"Mandarinfish": (0.07, [OWN])}),
    "royal-gramma": ("swim", {"Royal gramma": (0.08, [OWN])}),
    "sergeant-major": ("swim", {"Sergeant major": (0.17, [OWN])}),
    "blue-green-chromis": ("swim", {"Blue-green chromis": (0.08, [OWN])}),
    "cleaner-wrasse": ("swim", {"Cleaner wrasse": (0.1, [OWN])}),
    "yellow-boxfish": ("swim", {"Yellow boxfish": (0.2, [OWN])}),
    "humphead-wrasse": ("swim", {"Humphead wrasse": (1.8, [OWN])}),
    "coral-hind": ("swim", {"Coral hind": (0.35, [OWN])}),
    "oriental-sweetlips": ("swim", {"Oriental sweetlips": (0.6, [OWN])}),
    "sea-goldie": ("swim", {"Sea goldie": (0.12, [OWN])}),
    "foxface-rabbitfish": ("swim", {"Foxface rabbitfish": (0.22, [OWN])}),
    "tomato-clownfish": ("swim", {"Tomato clownfish": (0.13, [OWN])}),
    "pink-skunk-clownfish": ("swim", {"Pink skunk clownfish": (0.1, [OWN])}),
    "sailfin-tang": ("swim", {"Sailfin tang": (0.3, [OWN])}),
    "naso-tang": ("swim", {"Naso tang": (0.4, [OWN])}),
    "purple-tang": ("swim", {"Purple tang": (0.2, [OWN])}),
    "convict-tang": ("swim", {"Convict tang": (0.18, [OWN])}),
    "achilles-tang": ("swim", {"Achilles tang": (0.22, [OWN])}),
    "threadfin-butterflyfish": ("swim", {"Threadfin butterflyfish": (0.2, [OWN])}),
    "longnose-butterflyfish": ("swim", {"Longnose butterflyfish": (0.2, [OWN])}),
    "pennant-coralfish": ("swim", {"Pennant coralfish": (0.22, [OWN])}),
    "flame-angelfish": ("swim", {"Flame angelfish": (0.1, [OWN])}),
    "bicolor-angelfish": ("swim", {"Bicolor angelfish": (0.14, [OWN])}),
    "queen-angelfish": ("swim", {"Queen angelfish": (0.35, [OWN])}),
    "french-angelfish": ("swim", {"French angelfish": (0.38, [OWN])}),
    "coral-beauty": ("swim", {"Coral beauty": (0.1, [OWN])}),
    "rock-beauty": ("swim", {"Rock beauty": (0.22, [OWN])}),
    "queen-triggerfish": ("swim", {"Queen triggerfish": (0.4, [OWN])}),
    "orange-lined-triggerfish": ("swim", {"Orange lined triggerfish": (0.28, [OWN])}),
    "redtoothed-triggerfish": ("swim", {"Redtoothed triggerfish": (0.35, [OWN])}),
    "yellowtail-damselfish": ("swim", {"Yellowtail damselfish": (0.06, [OWN])}),
    "blue-devil": ("swim", {"Blue devil": (0.08, [OWN])}),
    "humbug-damselfish": ("swim", {"Humbug damselfish": (0.09, [OWN])}),
    "domino-damselfish": ("swim", {"Domino damselfish": (0.13, [OWN])}),
    "firefish": ("swim", {"Firefish": (0.08, [OWN])}),
    "yellow-coral-goby": ("swim", {"Yellow coral goby": (0.035, [OWN])}),
    "flame-hawkfish": ("swim", {"Flame hawkfish": (0.09, [OWN])}),
    "longnose-hawkfish": ("swim", {"Longnose hawkfish": (0.12, [OWN])}),
    "moon-wrasse": ("swim", {"Moon wrasse": (0.25, [OWN])}),
    "sixline-wrasse": ("swim", {"Sixline wrasse": (0.08, [OWN])}),
    "harlequin-tuskfish": ("swim", {"Harlequin tuskfish": (0.25, [OWN])}),
    "bird-wrasse": ("swim", {"Bird wrasse": (0.26, [OWN])}),
    "bluestripe-snapper": ("swim", {"Bluestripe snapper": (0.3, [OWN])}),
    "harlequin-sweetlips": ("swim", {"Harlequin sweetlips": (0.15, [OWN])}),
    "pajama-cardinalfish": ("swim", {"Pajama cardinalfish": (0.08, [OWN])}),
    "sabre-squirrelfish": ("swim", {"Sabre squirrelfish": (0.4, [OWN])}),
    "humpback-grouper": ("swim", {"Humpback grouper": (0.6, [OWN])}),
    "trumpetfish": ("swim", {"Trumpetfish": (0.65, [OWN])}),
    "longhorn-cowfish": ("swim", {"Longhorn cowfish": (0.35, [OWN])}),
    "bluespine-unicornfish": ("swim", {"Bluespine unicornfish": (0.6, [OWN])}),
    "scombridae": ("swim", {"Bluefin tuna": (2.5, [OWN])}),
    "tetraodontiformes": ("swim", {"Porcupinefish": (0.4, [OWN])}),
    "istiophoriformes": ("swim", {"Sailfish": (3, [OWN])}),
    "lophiiformes": ("swim", {"Anglerfish": (0.15, [OWN])}),
    "myctophiformes": ("swim", {"Lanternfish": (0.1, [OWN])}),
    "gadiformes": ("swim", {"Atlantic cod": (1, [OWN, (.5, tint(14, 1.6, 0, lambda h, s, l: l < .75))])}),  # red-brown from eating shellfish
    "salmoniformes": ("swim", {"Atlantic salmon": (0.9, [OWN])}, {"turn": 38}),
    "lampriformes": ("swim", {"Giant oarfish": (8, [OWN])}),
    "actinistia": ("swim", {
        "African coelacanth": (1.8, [OWN]),
        "Indonesian coelacanth": (1.4, [(1, tint(26, .95, 0, lambda h, s, l: h > 180 and l < .8))])}),
    "holocephali": ("swim", {"Spotted ratfish": (0.8, [OWN])}),
    # sharks drawn for the game
    "great-white": ("swim", {"Great white shark": (4.9, [OWN])}),
    "tiger-shark": ("swim", {"Tiger shark": (4, [OWN])}),
    "bull-shark": ("swim", {"Bull shark": (2.8, [OWN])}),
    "blacktip-reef-shark": ("swim", {"Blacktip reef shark": (1.5, [OWN])}),
    "whitetip-reef-shark": ("swim", {"Whitetip reef shark": (1.6, [OWN])}),
    "blue-shark": ("swim", {"Blue shark": (3, [OWN])}),
    "shortfin-mako": ("swim", {"Shortfin mako": (3, [OWN])}),
    "thresher-shark": ("swim", {"Thresher shark": (5, [OWN])}),
    "lemon-shark": ("swim", {"Lemon shark": (3, [OWN])}),
    "nurse-shark": ("swim", {"Nurse shark": (2.7, [OWN])}),
    "zebra-shark": ("swim", {"Zebra shark": (2.4, [OWN])}),
    "leopard-shark": ("swim", {"Leopard shark": (1.4, [OWN])}),
    "goblin-shark": ("swim", {"Goblin shark": (3.5, [OWN])}),
    "basking-shark": ("swim", {"Basking shark": (8, [OWN])}),
    "epaulette-shark": ("swim", {"Epaulette shark": (0.9, [OWN])}),
    "sand-tiger-shark": ("swim", {"Sand tiger shark": (2.7, [OWN])}),
    "carcharhiniformes": ("swim", {"Hammerhead shark": (3.5, [OWN])}, {"turn": 25}),
    "heterodontiformes": ("swim", {"Port Jackson shark": (1.4, [OWN])}),
    "orectolobiformes": ("swim", {"Whale shark": (12, [OWN])}, {"skip": [3, 6]}),
    "squaliformes": ("swim", {"Spiny dogfish": (1, [OWN])}, {"skip": [2]}),
    "batoidea": ("swim", {"Giant manta ray": (6, [OWN, (.3, lambda h, s, l: (h, s, min(l, .32) * .75))])}, {"turn": 40}),  # black form
    "chelonioidea": ("swim", {
        "Green turtle": (1.3, [OWN]),
        "Hawksbill turtle": (0.9, [(1, tint(28, 1.15, 0, lambda h, s, l: s > .15 and h > 52))])}, {"turn": 45}),
    # whales, a ray and an eel drawn for the game
    "narwhal": ("swim", {"Narwhal": (6.8, [OWN])}),
    "orca": ("swim", {"Orca": (7, [OWN])}),
    "beluga-whale": ("swim", {"Beluga whale": (4.5, [OWN])}),
    "humpback-whale": ("swim", {"Humpback whale": (14, [OWN])}),
    "blue-whale": ("swim", {"Blue whale": (25, [OWN])}),
    "spotted-eagle-ray": ("swim", {"Spotted eagle ray": (4, [OWN])}),
    "giant-moray": ("swim", {"Giant moray": (2, [OWN])}),
    "delphinidae": ("swim", {"Bottlenose dolphin": (3, [OWN, (.06, lambda h, s, l: (345, .6, .5 + l * .5) if l > .12 else (h, s, l))])}),  # albino, pink
    "physeteroidea": ("swim", {"Sperm whale": (15, [OWN, (.06, lambda h, s, l: (40, .15, .52 + l * .48) if l > .12 else (h, s, l))])}, {"turn": -108}),  # white
    "ziphiidae": ("swim", {"Cuvier's beaked whale": (6, [OWN])}),
    "sirenia": ("swim", {"Manatee": (3, [OWN])}, {"skip": [13, 14, 15, 16]}),
    "phocidae": ("swim", {"Harbour seal": (1.7, [
        OWN, (.7, lambda h, s, l: (h, s, l * .6)),  # dark coat
        (.15, lambda h, s, l: (18, .5, l * .85) if l > .12 else (h, s, l))])}),  # rust-red coat, San Francisco Bay
    "sphenisciformes": ("swim", {"Adélie penguin": (0.7, [OWN, (.06, lambda h, s, l: (30, .3, l * .7 + .38) if l < .6 and h > 200 else (h, s, l))])}, {"skip": [5]}),  # brown mutation
    "euphausiacea": ("swim", {"Antarctic krill": (0.06, [OWN])}, {"alone": True}),
    "octopodiformes": ("drift", {"Common octopus": (0.9, [
        OWN, (.7, tint(20, .55, -.1, ORANGE)), (.4, tint(28, .5, .22, ORANGE))])}),  # it changes colour to hide
    "decapodiformes": ("swim", {"Giant squid": (11, [OWN])}, {"skip": [3]}),
    "nautiloidea": ("drift", {"Chambered nautilus": (0.22, [OWN])}),
    "scyphozoa": ("drift", {
        "Lion's mane jellyfish": (3, [OWN, (.6, tint(38, .8, .08))]),
        "Blue jellyfish": (0.5, [(1, tint(222, .75, .06))])}),
    "cubozoa": ("drift", {"Sea wasp": (2, [OWN])}),
    "hydrozoa": ("drift", {"Man o' war": (1, [OWN, (.5, tint(318, .9, .04))])}, {"skip": [21, 22]}),  # pink floats
    "ctenophora": ("drift", {"Sea gooseberry": (0.1, [OWN])}),
    "syngnathiformes": ("drift", {"Common seahorse": (0.17, [OWN, (.8, tint(28, .25, -.32, lambda h, s, l: s > .25))])}),  # yellow and black phases
    "lutrinae": ("drift", {"Sea otter": (1.3, [OWN])}),
    "brachyura": ("crawl", {"Fiddler crab": (0.08, [OWN])}),
    "achelata": ("crawl", {
        "Caribbean spiny lobster": (0.5, [OWN]),
        "California spiny lobster": (0.6, [(1, tint(4, 1, -.04, lambda h, s, l: s > .4 and l < .75))])}),
    "astacidea": ("crawl", {
        "European lobster": (0.5, [OWN]),
        "American lobster": (0.6, [
            (1, tint(24, .85, -.02, lambda h, s, l: h > 180 and l > .1)),
            (.06, tint(43, 1.6, .22, lambda h, s, l: h > 180 and l > .1)),  # yellow
            (.06, lambda h, s, l: (215, .2, .6 + l * .4) if l > .1 else (h, s, l))])}),  # white
    "caridea": ("crawl", {"Pistol shrimp": (0.05, [OWN])}),
    "anomura": ("crawl", {"Hermit crab": (0.1, [OWN])}),
    "xiphosura": ("crawl", {"Horseshoe crab": (0.5, [OWN])}, {"turn": 45}),
    "stomatopoda": ("crawl", {"Peacock mantis shrimp": (0.15, [OWN])}),
    "asteroidea": ("crawl", {"Common starfish": (0.25, [
        OWN, (.7, tint(282, .5, -.1, lambda h, s, l: l < .75)), (.7, tint(30, .5, .02, lambda h, s, l: l < .75))])}),  # violet, pale brown
    "ophiuroidea": ("crawl", {"Common brittle star": (0.2, [OWN, (.8, tint(12, 1.6, .06)), (.6, tint(44, 1.4, .1))])}),  # red, yellow
    "echinoidea": ("crawl", {
        "Purple sea urchin": (0.1, [OWN]),
        "Red sea urchin": (0.18, [(1, tint(350, 1.05, -.08))])}),
    "holothuroidea": ("crawl", {"Sea apple": (0.15, [OWN])}, {"alone": True}),
    "nudibranchia": ("crawl", {"Blue dragon": (0.03, [OWN])}, {"turn": -45}),
    "otariidae": ("crawl", {"California sea lion": (2.2, [OWN])}),
    "odobenidae": ("crawl", {"Walrus": (3.2, [OWN])}),
    "phocoenidae": ("swim", {"Vaquita": (1.4, [OWN])}),
    "hexanchiformes": ("swim", {"Frilled shark": (1.6, [OWN])}),
    "acipenseriformes": ("swim", {"Beluga sturgeon": (3.5, [OWN])}, {"turn": -18}),
    "petromyzontiformes": ("swim", {"Sea lamprey": (0.8, [OWN])}),
    "myxini": ("swim", {"Hagfish": (0.5, [OWN])}),
    "gobiiformes": ("crawl", {"Mudskipper": (0.15, [OWN])}),
    "cardiida-venerida": ("crawl", {"Giant clam": (1.2, [OWN])}),
    "pectinidae": ("drift", {"Scallop": (0.1, [OWN])}, {"turn": -50}),
    "vetigastropoda": ("crawl", {"Red abalone": (0.25, [OWN])}),
    "polyplacophora": ("crawl", {"Chiton": (0.08, [OWN])}),
    "pycnogonida": ("crawl", {"Sea spider": (0.3, [OWN])}),
}
DRAWN |= {name: art for name, (*_, art) in SEA.items()}
ANIMALS |= {name: (move, {name: (length, [OWN])}) for name, (move, length, _) in SEA.items()}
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
    move, species, *more = ANIMALS[slug]
    more = more[0] if more else {}
    if slug in DRAWN:
        art = DRAWN[slug]
    else:
        drop = {*BACK[slug], *more.get("skip", [])}
        art = "".join(p for i, p in enumerate(pieces(slug)) if i not in drop or p.startswith(("<clipPath", "<defs")))
    rows = []
    for name, (length, forms) in species.items():
        key = re.sub(r"\W+", "-", name.lower().replace("'", "").replace("é", "e"))
        for n, (_, rule) in enumerate(forms):
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-226 -167 900 667" width="1800" height="1334">{recolour(art, rule) if rule else art}</svg>'
            # the view is wider than the card, so parts beyond its edge are not cut off
            im = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert("RGBA")
            if more.get("alone"):
                im = biggest(im)
            box = im.getchannel("A").getbbox()
            assert box[0] > 0 and box[1] > 0 and box[2] < im.width and box[3] < im.height, f"{name} is cut off"
            im = im.crop(box).rotate(-more.get("turn", 0), Image.BICUBIC, expand=True)
            im = im.crop(im.getchannel("A").getbbox())
            im.thumbnail((SIDE, SIDE), Image.LANCZOS)
            im.save(HERE / f"www/art/{key}-{n}.webp", quality=82, method=4)
        rows.append({"id": key, "name": name, "from": slug, "move": move, "length": length, "w": im.width, "h": im.height, "forms": [f[0] for f in forms]})
    return rows


if __name__ == "__main__":
    tree = load_tree()
    (HERE / "www/art").mkdir(parents=True, exist_ok=True)
    for old in (HERE / "www/art").glob("*.webp"):
        old.unlink()
    with ProcessPoolExecutor() as pool:
        rows = [row for group in pool.map(cut, ANIMALS) for row in group]
    assert not [s for s in ANIMALS if s not in DRAWN and tree[s]["extinct"]], "extinct animals stay out of the game"
    assert len({r["id"] for r in rows}) == len(rows), "two species share a name"
    (HERE / "www/animals.js").write_text("// Made by art.py\nconst ANIMALS = [\n" + "".join(f"  {json.dumps(r, ensure_ascii=False)},\n" for r in rows) + "];\n", encoding="utf-8")
    print(f"{len(rows)} species, {sum(len(r['forms']) for r in rows)} pictures, "
          f"{sum(p.stat().st_size for p in (HERE / 'www/art').glob('*.webp')) / 1e6:.1f} MB")
