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
from draw_more import MORE, SWIM  # noqa: E402
from draw_fresh import FRESH  # noqa: E402
from decor import DECOR  # noqa: E402
from facts import FACTS, info  # noqa: E402
from nature import BOOK, GLOW, LIVES, TAPS  # noqa: E402


def tint(hue, sat=1, light=0, when=lambda h, s, l: s > .15):
    """Recolour rule: colours that match `when` move to `hue` (None keeps it), with saturation multiplied and lightness shifted."""
    return lambda h, s, l: (h if hue is None else hue, min(1, s * sat), min(1, max(0, l + light))) if when(h, s, l) else (h, s, l)


ORANGE = lambda h, s, l: s > .3 and h < 50  # noqa: E731

# Card drawing, or drawing in draw.py: how it moves (www/game.js draws each movement), its species, then optional: turn = degrees clockwise to level it, skip = drawing pieces to leave out,
# alone = keep only the biggest separate shape. A species has a name, the usual length in metres of a grown one (all that the picture shows,
# tail, arms and tentacles included), and its real-life colour forms as (how common, recolour rule).
# Only add a species or form that has this very shape and colour in nature.
OWN = (1, None)
ANIMALS = {
    "pomacentridae": ("fish", {
        "Ocellaris clownfish": (0.11, [OWN, (.3, tint(None, .15, -.42, ORANGE))]),  # black form, northern Australia
        "Maroon clownfish": (0.16, [(1, tint(352, .8, -.2, ORANGE))])}),
    "labridae": ("fish", {
        "Daisy parrotfish": (0.4, [OWN]),
        "Blue parrotfish": (0.9, [(1, tint(205, .95))]),
        "Midnight parrotfish": (0.8, [(1, tint(224, .9, -.2))])}),
    "lutjanidae": ("fish", {
        "Red snapper": (0.8, [OWN]),
        "Gray snapper": (0.5, [(1, tint(20, .22, -.04))])}),
    "perciformes": ("fish", {"Red lionfish": (0.38, [OWN, (.4, tint(None, .35, -.17, lambda h, s, l: s > .3 and l < .6))])}),  # estuary fish are almost black
    # coral reef fish drawn for the game, see draw.py
    "blue-tang": ("fish", {"Blue tang": (0.25, [OWN])}),
    "yellow-tang": ("fish", {"Yellow tang": (0.18, [OWN])}),
    "powder-blue-tang": ("fish", {"Powder blue tang": (0.23, [OWN])}),
    "moorish-idol": ("fish", {"Moorish idol": (0.22, [OWN])}),
    "copperband-butterflyfish": ("fish", {"Copperband butterflyfish": (0.18, [OWN])}),
    "raccoon-butterflyfish": ("fish", {"Raccoon butterflyfish": (0.2, [OWN])}),
    "emperor-angelfish": ("fish", {"Emperor angelfish": (0.35, [OWN])}),
    "royal-angelfish": ("fish", {"Royal angelfish": (0.22, [OWN])}),
    "clown-triggerfish": ("fish", {"Clown triggerfish": (0.45, [OWN])}),
    "picasso-triggerfish": ("fish", {"Picasso triggerfish": (0.25, [OWN])}),
    "banggai-cardinalfish": ("fish", {"Banggai cardinalfish": (0.08, [OWN])}),
    "mandarinfish": ("fish", {"Mandarinfish": (0.07, [OWN])}),
    "royal-gramma": ("fish", {"Royal gramma": (0.08, [OWN])}),
    "sergeant-major": ("fish", {"Sergeant major": (0.17, [OWN])}),
    "blue-green-chromis": ("fish", {"Blue-green chromis": (0.08, [OWN])}),
    "cleaner-wrasse": ("fish", {"Cleaner wrasse": (0.1, [OWN])}),
    "yellow-boxfish": ("fish", {"Yellow boxfish": (0.2, [OWN])}),
    "humphead-wrasse": ("fish", {"Humphead wrasse": (1.8, [OWN])}),
    "coral-hind": ("fish", {"Coral hind": (0.35, [OWN])}),
    "oriental-sweetlips": ("fish", {"Oriental sweetlips": (0.6, [OWN])}),
    "sea-goldie": ("fish", {"Sea goldie": (0.12, [OWN])}),
    "foxface-rabbitfish": ("fish", {"Foxface rabbitfish": (0.22, [OWN])}),
    "tomato-clownfish": ("fish", {"Tomato clownfish": (0.13, [OWN])}),
    "pink-skunk-clownfish": ("fish", {"Pink skunk clownfish": (0.1, [OWN])}),
    "sailfin-tang": ("fish", {"Sailfin tang": (0.3, [OWN])}),
    "naso-tang": ("fish", {"Naso tang": (0.4, [OWN])}),
    "purple-tang": ("fish", {"Purple tang": (0.2, [OWN])}),
    "convict-tang": ("fish", {"Convict tang": (0.18, [OWN])}),
    "achilles-tang": ("fish", {"Achilles tang": (0.22, [OWN])}),
    "threadfin-butterflyfish": ("fish", {"Threadfin butterflyfish": (0.2, [OWN])}),
    "longnose-butterflyfish": ("fish", {"Longnose butterflyfish": (0.2, [OWN])}),
    "pennant-coralfish": ("fish", {"Pennant coralfish": (0.22, [OWN])}),
    "flame-angelfish": ("fish", {"Flame angelfish": (0.1, [OWN])}),
    "bicolor-angelfish": ("fish", {"Bicolor angelfish": (0.14, [OWN])}),
    "queen-angelfish": ("fish", {"Queen angelfish": (0.35, [OWN])}),
    "french-angelfish": ("fish", {"French angelfish": (0.38, [OWN])}),
    "coral-beauty": ("fish", {"Coral beauty": (0.1, [OWN])}),
    "rock-beauty": ("fish", {"Rock beauty": (0.22, [OWN])}),
    "queen-triggerfish": ("fish", {"Queen triggerfish": (0.4, [OWN])}),
    "orange-lined-triggerfish": ("fish", {"Orange-lined triggerfish": (0.28, [OWN])}),
    "redtoothed-triggerfish": ("fish", {"Redtoothed triggerfish": (0.35, [OWN])}),
    "yellowtail-damselfish": ("fish", {"Yellowtail damselfish": (0.06, [OWN])}),
    "blue-devil": ("fish", {"Blue devil": (0.08, [OWN])}),
    "humbug-damselfish": ("fish", {"Humbug damselfish": (0.09, [OWN])}),
    "domino-damselfish": ("fish", {"Domino damselfish": (0.13, [OWN])}),
    "firefish": ("fish", {"Firefish": (0.08, [OWN])}),
    "yellow-coral-goby": ("fish", {"Yellow coral goby": (0.035, [OWN])}),
    "flame-hawkfish": ("fish", {"Flame hawkfish": (0.09, [OWN])}),
    "longnose-hawkfish": ("fish", {"Longnose hawkfish": (0.12, [OWN])}),
    "moon-wrasse": ("fish", {"Moon wrasse": (0.25, [OWN])}),
    "sixline-wrasse": ("fish", {"Sixline wrasse": (0.08, [OWN])}),
    "harlequin-tuskfish": ("fish", {"Harlequin tuskfish": (0.25, [OWN])}),
    "bird-wrasse": ("fish", {"Bird wrasse": (0.26, [OWN])}),
    "bluestripe-snapper": ("fish", {"Bluestripe snapper": (0.3, [OWN])}),
    "harlequin-sweetlips": ("fish", {"Harlequin sweetlips": (0.15, [OWN])}),
    "pajama-cardinalfish": ("fish", {"Pajama cardinalfish": (0.08, [OWN])}),
    "sabre-squirrelfish": ("fish", {"Sabre squirrelfish": (0.4, [OWN])}),
    "humpback-grouper": ("fish", {"Humpback grouper": (0.6, [OWN])}),
    "trumpetfish": ("fish", {"Trumpetfish": (0.65, [OWN])}),
    "longhorn-cowfish": ("fish", {"Longhorn cowfish": (0.35, [OWN])}),
    "bluespine-unicornfish": ("fish", {"Bluespine unicornfish": (0.6, [OWN])}),
    "scombridae": ("fish", {"Bluefin tuna": (2.5, [OWN])}),
    "tetraodontiformes": ("fish", {"Porcupinefish": (0.4, [OWN])}),
    "istiophoriformes": ("fish", {"Sailfish": (3, [OWN])}),
    "lophiiformes": ("fish", {"Anglerfish": (0.15, [OWN])}),
    "myctophiformes": ("fish", {"Lanternfish": (0.1, [OWN])}),
    "gadiformes": ("fish", {"Atlantic cod": (1, [OWN, (.5, tint(14, 1.6, 0, lambda h, s, l: l < .75))])}),  # red-brown from eating shellfish
    "salmoniformes": ("fish", {"Atlantic salmon": (0.9, [OWN])}, {"turn": 38}),
    "lampriformes": ("eel", {"Giant oarfish": (8, [OWN])}),
    "actinistia": ("fish", {
        "African coelacanth": (1.8, [OWN]),
        "Indonesian coelacanth": (1.4, [(1, tint(26, .95, 0, lambda h, s, l: h > 180 and l < .8))])}),
    "holocephali": ("fish", {"Spotted ratfish": (0.8, [OWN])}),
    # sharks drawn for the game
    "great-white": ("fish", {"Great white shark": (4.9, [OWN])}),
    "tiger-shark": ("fish", {"Tiger shark": (4, [OWN])}),
    "bull-shark": ("fish", {"Bull shark": (2.8, [OWN])}),
    "blacktip-reef-shark": ("fish", {"Blacktip reef shark": (1.5, [OWN])}),
    "whitetip-reef-shark": ("fish", {"Whitetip reef shark": (1.6, [OWN])}),
    "blue-shark": ("fish", {"Blue shark": (3, [OWN])}),
    "shortfin-mako": ("fish", {"Shortfin mako": (3, [OWN])}),
    "thresher-shark": ("fish", {"Thresher shark": (5, [OWN])}),
    "lemon-shark": ("fish", {"Lemon shark": (3, [OWN])}),
    "nurse-shark": ("fish", {"Nurse shark": (2.7, [OWN])}),
    "zebra-shark": ("fish", {"Zebra shark": (2.4, [OWN])}),
    "leopard-shark": ("fish", {"Leopard shark": (1.4, [OWN])}),
    "goblin-shark": ("fish", {"Goblin shark": (3.5, [OWN])}),
    "basking-shark": ("fish", {"Basking shark": (8, [OWN])}),
    "epaulette-shark": ("fish", {"Epaulette shark": (0.9, [OWN])}),
    "sand-tiger-shark": ("fish", {"Sand tiger shark": (2.7, [OWN])}),
    "carcharhiniformes": ("fish", {"Hammerhead shark": (3.5, [OWN])}, {"turn": 25}),
    "heterodontiformes": ("fish", {"Port Jackson shark": (1.4, [OWN])}),
    "orectolobiformes": ("fish", {"Whale shark": (12, [OWN])}, {"skip": [3, 6]}),
    "squaliformes": ("fish", {"Spiny dogfish": (1, [OWN])}, {"skip": [2]}),
    "batoidea": ("ray", {"Giant manta ray": (6, [OWN, (.3, lambda h, s, l: (h, s, min(l, .32) * .75))])}, {"turn": 40}),  # black form
    "chelonioidea": ("turtle", {
        "Green turtle": (1.3, [OWN]),
        "Hawksbill turtle": (0.9, [(1, tint(28, 1.15, 0, lambda h, s, l: s > .15 and h > 52))])}, {"turn": 45}),
    # whales, a ray and an eel drawn for the game
    "narwhal": ("whale", {"Narwhal": (6.8, [OWN])}),
    "orca": ("whale", {"Orca": (7, [OWN])}),
    "beluga-whale": ("whale", {"Beluga whale": (4.5, [OWN])}),
    "humpback-whale": ("whale", {"Humpback whale": (14, [OWN])}),
    "blue-whale": ("whale", {"Blue whale": (25, [OWN])}),
    "spotted-eagle-ray": ("ray", {"Spotted eagle ray": (4, [OWN])}),
    "giant-moray": ("eel", {"Giant moray": (2, [OWN])}),
    "delphinidae": ("whale", {"Bottlenose dolphin": (3, [OWN, (.06, lambda h, s, l: (345, .6, .5 + l * .5) if l > .12 else (h, s, l))])}),  # albino, pink
    "physeteroidea": ("whale", {"Sperm whale": (15, [OWN, (.06, lambda h, s, l: (40, .15, .52 + l * .48) if l > .12 else (h, s, l))])}, {"turn": -108}),  # white
    "ziphiidae": ("whale", {"Cuvier's beaked whale": (6, [OWN])}),
    "sirenia": ("whale", {"Manatee": (3, [OWN]), "Amazonian manatee": (2.5, [(1, lambda h, s, l: (h, s, l * .62))])}, {"skip": [13, 14, 15, 16]}),
    "phocidae": ("fish", {"Harbour seal": (1.7, [
        OWN, (.7, lambda h, s, l: (h, s, l * .6)),  # dark coat
        (.15, lambda h, s, l: (18, .5, l * .85) if l > .12 else (h, s, l))])}),  # rust-red coat, San Francisco Bay
    "sphenisciformes": ("fly", {"Adélie penguin": (0.7, [OWN, (.06, lambda h, s, l: (30, .3, l * .7 + .38) if l < .6 and h > 200 else (h, s, l))])}, {"skip": [5]}),  # brown mutation
    "euphausiacea": ("fish", {"Antarctic krill": (0.06, [OWN])}, {"alone": True}),
    "octopodiformes": ("octopus", {"Common octopus": (0.9, [
        OWN, (.7, tint(20, .55, -.1, ORANGE)), (.4, tint(28, .5, .22, ORANGE))])}),  # it changes colour to hide
    "decapodiformes": ("squid", {"Giant squid": (11, [OWN])}, {"skip": [3]}),
    "nautiloidea": ("squid", {"Chambered nautilus": (0.22, [OWN])}),
    "scyphozoa": ("jelly", {
        "Lion's mane jellyfish": (3, [OWN, (.6, tint(38, .8, .08))]),
        "Blue jellyfish": (0.5, [(1, tint(222, .75, .06))])}),
    "cubozoa": ("jelly", {"Sea wasp": (2, [OWN])}),
    "hydrozoa": ("float", {"Man o' war": (1, [OWN, (.5, tint(318, .9, .04))])}, {"skip": [21, 22]}),  # pink floats
    "ctenophora": ("hover", {"Sea gooseberry": (0.1, [OWN])}),
    "syngnathiformes": ("hover", {"Common seahorse": (0.17, [OWN, (.8, tint(28, .25, -.32, lambda h, s, l: s > .25))])}),  # yellow and black phases
    "lutrinae": ("float", {"Sea otter": (1.3, [OWN])}),
    "brachyura": ("walk", {"Fiddler crab": (0.08, [OWN])}),
    "achelata": ("walk", {
        "Caribbean spiny lobster": (0.5, [OWN]),
        "California spiny lobster": (0.6, [(1, tint(4, 1, -.04, lambda h, s, l: s > .4 and l < .75))])}),
    "astacidea": ("walk", {
        "European lobster": (0.5, [OWN]),
        "American lobster": (0.6, [
            (1, tint(24, .85, -.02, lambda h, s, l: h > 180 and l > .1)),
            (.06, tint(43, 1.6, .22, lambda h, s, l: h > 180 and l > .1)),  # yellow
            (.06, lambda h, s, l: (215, .2, .6 + l * .4) if l > .1 else (h, s, l))]),  # white
        "White-clawed crayfish": (0.1, [(1, tint(34, .55, .06, lambda h, s, l: h > 180 and l > .1))]),
        "Tasmanian giant crayfish": (0.5, [(1, tint(165, .45, -.06, lambda h, s, l: h > 180 and l > .1))])}),
    "caridea": ("walk", {"Pistol shrimp": (0.05, [OWN])}),
    "anomura": ("walk", {"Hermit crab": (0.1, [OWN])}),
    "xiphosura": ("walk", {"Horseshoe crab": (0.5, [OWN])}, {"turn": 45}),
    "stomatopoda": ("walk", {"Peacock mantis shrimp": (0.15, [OWN])}),
    "asteroidea": ("creep", {"Common starfish": (0.25, [
        OWN, (.7, tint(282, .5, -.1, lambda h, s, l: l < .75)), (.7, tint(30, .5, .02, lambda h, s, l: l < .75))])}),  # violet, pale brown
    "ophiuroidea": ("creep", {"Common brittle star": (0.2, [OWN, (.8, tint(12, 1.6, .06)), (.6, tint(44, 1.4, .1))])}),  # red, yellow
    "echinoidea": ("creep", {
        "Purple sea urchin": (0.1, [OWN]),
        "Red sea urchin": (0.18, [(1, tint(350, 1.05, -.08))])}),
    "holothuroidea": ("wave", {"Sea apple": (0.15, [OWN])}, {"alone": True}),
    "nudibranchia": ("float", {"Blue dragon": (0.03, [OWN])}, {"turn": -45}),
    "otariidae": ("fly", {"California sea lion": (2.2, [OWN])}),
    "odobenidae": ("fish", {"Walrus": (3.2, [OWN])}),
    "phocoenidae": ("whale", {"Vaquita": (1.4, [OWN])}),
    "hexanchiformes": ("eel", {"Frilled shark": (1.6, [OWN])}),
    "acipenseriformes": ("fish", {"Beluga sturgeon": (3.5, [OWN])}, {"turn": -18}),
    "petromyzontiformes": ("eel", {"Sea lamprey": (0.8, [OWN])}),
    "myxini": ("eel", {"Hagfish": (0.5, [OWN])}),
    "gobiiformes": ("walk", {"Mudskipper": (0.15, [OWN])}),
    "cardiida-venerida": ("open", {"Giant clam": (1.2, [OWN])}),
    "pectinidae": ("jelly", {"Scallop": (0.1, [OWN])}, {"turn": -50}),
    "vetigastropoda": ("creep", {"Red abalone": (0.25, [OWN])}),
    "polyplacophora": ("creep", {"Chiton": (0.08, [OWN])}),
    "pycnogonida": ("walk", {"Sea spider": (0.3, [OWN])}),
    # decorations
    "octocorallia": ("sway", {"Sea fan": (0.8, [OWN])}),
    "demospongiae": ("still", {"Tube sponge": (0.8, [OWN])}),
    "tunicata": ("open", {"Blue sea squirt": (0.1, [OWN])}),
    "actiniaria": ("wave", {"Dahlia anemone": (0.2, [OWN])}),
    "crinoidea": ("sway", {"Sea lily": (0.6, [OWN])}),
    "staurozoa": ("sway", {"Stalked jellyfish": (0.05, [OWN])}),
    # fresh water
    "monotremata": ("fly", {"Platypus": (0.5, [OWN])}),
    "characiformes": ("fish", {"Red-bellied piranha": (0.25, [OWN])}),
    "gymnotiformes": ("eel", {"Electric eel": (2, [OWN])}),
    "polypteriformes": ("fish", {"Barred bichir": (0.35, [OWN])}, {"turn": 35}),
    "cichlidae": ("fish", {"Freshwater angelfish": (0.13, [OWN])}),
    "Axolotl": ("eel", {"Axolotl": (0.25, [
        OWN, (.7, lambda h, s, l: (70, .22, l * .42) if l > .2 else (h, s, l)),  # wild
        (.4, lambda h, s, l: (46, .85, l * .92) if l > .2 else (h, s, l))])}),  # golden
    "Koi": ("fish", {"Koi": (0.6, [
        OWN, (.6, tint(0, .05, -.4, lambda h, s, l: h < 14 and s > .5)),  # white and black
        (.5, lambda h, s, l: (44, .8, .58) if h < 14 and s > .5 else (44, .8, l * .62) if l > .3 else (h, s, l))])}),  # gold
    "Siamese fighting fish": ("fish", {"Siamese fighting fish": (0.065, [
        OWN, (1, tint(352, 1, 0, lambda h, s, l: 200 < h < 260)), (.6, tint(174, .9, 0, lambda h, s, l: 200 < h < 260))])}),
    "Guppy": ("fish", {"Guppy": (0.04, [OWN, (.8, tint(215, .9, 0, lambda h, s, l: h < 40 and s > .6)), (.7, tint(50, 1, 0, lambda h, s, l: h < 40 and s > .6))])}),
    "Southern platyfish": ("fish", {"Southern platyfish": (0.05, [OWN, (.7, tint(46, 1, .02, lambda h, s, l: h < 40 and s > .5))])}),
    "African clawed frog": ("turtle", {"African clawed frog": (0.11, [OWN, (.25, lambda h, s, l: (38, .55, l * .5 + .45) if l > .15 else (h, s, l))])}),  # albino
    "Cherry shrimp": ("walk", {"Cherry shrimp": (0.03, [OWN, (.5, tint(214, .8, 0, lambda h, s, l: s > .4)), (.4, tint(48, 1, .02, lambda h, s, l: s > .4))])}),
    "hexactinellida": ("still", {"Venus's flower basket": (0.3, [OWN])}),
    "ostreidae": ("open", {"Pacific oyster": (0.2, [OWN])}),
    "mytilidae": ("still", {"Blue mussels": (0.2, [OWN])}),
    "patellogastropoda": ("still", {"Common limpet": (0.06, [OWN])}),
}
SEA |= MORE | FRESH | DECOR
DRAWN |= {name: art for name, (*_, art) in SEA.items()} | SWIM
ANIMALS |= {name: (move, {name: (length, [OWN])}) for name, (move, length, _) in SEA.items() if name not in ANIMALS}
FIXED = "sway", "wave", "open", "creep", "still", "smoke"  # motions of the decorations: living things that stay put or barely move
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
        fixed = move in FIXED
        row = {"id": key, "name": name, "move": move, "length": length, "w": im.width, "h": im.height, "forms": [f[0] for f in forms],
               "places": [place.rstrip("*") for place, who in LIVES.items() if name in who and place.endswith("*") == fixed]}
        assert row["places"], f"{name} lives nowhere"
        if not fixed:
            row |= {"page": next((page for page, who in BOOK.items() if name in who), "fish"), "taps": [tap for tap, who in TAPS.items() if name in who]}
            row["info"] = info(name, row["places"])
            if name in GLOW:
                row["glow"] = GLOW[name]
        rows.append(row)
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
    unknown = {n for table in (LIVES, BOOK, TAPS) for who in table.values() for n in who} | {*GLOW} | {*FACTS}
    assert not (unknown := unknown - {r["name"] for r in rows}), f"nature.py or facts.py names animals that are not drawn: {unknown}"
    order = [n for place, who in LIVES.items() if place.endswith("*") for n in who]  # the tray shows them as nature.py lists them
    animals, decor = [r for r in rows if r["move"] not in FIXED], sorted((r for r in rows if r["move"] in FIXED), key=lambda r: order.index(r["name"]))
    (HERE / "www/animals.js").write_text("// Made by art.py\n" + "".join(f"const {name} = [\n" + "".join(f"  {json.dumps(r, ensure_ascii=False)},\n" for r in part) + "];\n" for name, part in (("ANIMALS", animals), ("DECOR", decor))), encoding="utf-8")
    print(f"{len(animals)} animals, {len(decor)} decorations, {sum(len(r['forms']) for r in rows)} pictures, "
          f"{sum(p.stat().st_size for p in (HERE / 'www/art').glob('*.webp')) / 1e6:.1f} MB")
