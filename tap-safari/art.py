"""Cut the game's animals out of the cards and draw.py: www/art/<species>-<form>.webp and www/animals.js. Run after changing a card, a drawing or species.py."""
import json
import sys
import unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from draw_home import DRAWN, SCENERY  # first, it puts the card tools on the path
from PIL import Image
from _back import BACK
from _card import load_tree
from _cut import key_of, picture, recolour, tint
from _group import pieces
from species import ANIMALS, DECOR, FOOD, PAGES, PLACES, REGION, SEASIDE

HERE = Path(__file__).resolve().parent
FISH = HERE.parent / "tap-fish"
sys.path.append(str(FISH))
import facts as sea  # noqa: E402 -- the stories of Tap Fish

REGION, FOOD = sea.REGION | REGION, sea.FOOD | FOOD
DARK = lambda h, s, l: (h, s * .6, l * .42)  # noqa: E731
# Real colour forms and other changes, by species: one recolour rule per form.
COLOURS = {
    "Pet rabbit": (lambda h, s, l: (30, s * .2, min(.98, .3 + l * .8)) if l > .16 else (h, s, l), lambda h, s, l: (24, s * .5, l * .45), lambda h, s, l: (26, min(1, s * 1.7), l * 1.02)),
    "Giant African snail": (lambda h, s, l: (24, s * .8, l * .72),),
    "Blind cave crayfish": (lambda h, s, l: (24, s * .35, l if l < .12 else .66 + l * .32),),
    "Antarctic fur seal": (lambda h, s, l: (h, s * .55, l * .85),), "Eastern grey kangaroo": (tint(32, .22, .02),), "Emu": (lambda h, s, l: (28, min(1, s * 1.5 + .08), l * .72),),
    "Brown pelican": (lambda h, s, l: (30, .28, l * .5) if s < .5 and l > .55 else (h, s, l),), "Pygmy hippopotamus": (lambda h, s, l: (280, s * .4, l * .55),),
    "Blue-and-yellow macaw": (lambda h, s, l: (46, s, min(.9, l + .06)) if s > .3 and (h < 20 or h > 340) else (h, s, l),), "Hyacinth macaw": (tint(226, .9, -.03, lambda h, s, l: s > .3),),
    "Blue poison dart frog": (tint(212, .95, 0, lambda h, s, l: s > .25),), "Golden poison frog": (tint(47, 1.1, .04, lambda h, s, l: s > .25),),
    "Common blue morpho": (tint(207, 1, .02, lambda h, s, l: s > .5),), "Common green birdwing": (tint(138, .7, -.18, lambda h, s, l: s > .4 and l > .5),),
    "Common frog": (tint(34, .8, 0, lambda h, s, l: 45 < h < 160),), "Common brimstone": (lambda h, s, l: (58, .85, l * .72 if l > .6 else .5),),
    "Leopard": (None, DARK), "Grey wolf": (None, DARK), "Arctic hare": (lambda h, s, l: (h, s * .15, l if l < .2 else .72 + l * .28),), "Nile crocodile": (tint(52, 1.5, .05, lambda h, s, l: 60 < h < 200 and l < .7),)}
TURN = {"Seven-spot ladybird": 55, "Striped shield bug": 60, "Green tiger beetle": 40, "Rosalia longicorn": 20, "Common earwig": 140, "Mexican redknee tarantula": 55, "Wolf spider": 35, "Camel spider": 35, "Emperor dragonfly": 62,
        "African clawed frog": 10, **dict.fromkeys(("Emperor penguin", "King penguin", "Chinstrap penguin", "Southern rockhopper penguin", "Little penguin", "African penguin"), -80),
        "Common kingfisher": -35, "Peregrine falcon": -30, "Chinese softshell turtle": 50}
# their card also shows dust, prey or sound waves beside them
ALONE = {"Cheetah", "Thomson's gazelle", "Lowland streaked tenrec", "Greater horseshoe bat", "Western diamondback rattlesnake", "Eurasian curlew", "Edible frog", "Common frog", "Agave", "Saguaro cactus"}
TAPS = "", "spray", "stink", "curl", "shake", "leap"
MOVES = "walk", "run", "hop", "waddle", "slither", "stay", "swim", "fly", "wing", "glide", "flutter", "climb", "hang", "perch"


def plain(name):
    """The id of an animal: ASCII only, as it is also a file name."""
    return key_of(unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode())


def words(text):
    return [w.strip() for w in text.split(",") if w.strip()]


def drawing(slug):
    if slug in DRAWN or slug in SCENERY:
        return (DRAWN | SCENERY)[slug]
    return "".join(p for i, p in enumerate(pieces(slug)) if i not in BACK[slug] or p.startswith(("<clipPath", "<defs")))


def pictures(slugs, name):
    """Save every form; returns the size of the first and how common each is."""
    share, size = [], None
    for n, slug in enumerate(words(slugs)):
        slug, _, weight = slug.partition("*")
        rule = COLOURS.get(name, ())[n:n + 1]
        im = picture(recolour(drawing(slug), rule[0]) if rule and rule[0] else drawing(slug), name, TURN.get(name, 0), name in ALONE)
        im.save(HERE / f"www/art/{plain(name)}-{n}.webp", quality=82, method=4)
        size = size or im.size
        share.append(float(weight or 1))
    return {"w": size[0], "h": size[1], "forms": share}


def story(name, places, latin, nama, region, food, fact, fakta):
    food = words(food)
    return {"latin": latin, "en": [name, f"{sentence([PLACES[p][0] for p in places])} ({region})", sentence(food), fact],
            "id": [nama, f"{sentence([PLACES[p][1] for p in places])} ({REGION[region]})", sentence([FOOD[f] for f in food]), fakta]}


def visitor(row):
    """An animal of the shore, taken from Tap Fish."""
    name, move, places, page, tap, voice = row
    assert move in MOVES and page in PAGES and tap in TAPS and {*words(places)} <= {*PLACES}, name
    old = next(json.loads(line.strip(" ,\n")) for line in (FISH / "www/animals.js").open(encoding="utf-8") if f'"name": "{name}"' in line)
    im = Image.open(FISH / f"www/art/{old['id']}-0.webp").convert("RGBA")
    key = plain(old["id"])
    if turn := TURN.get(name):  # penguins swim lying down there; here they stand
        im = im.rotate(-turn, Image.BICUBIC, expand=True)
    im = im.crop(im.getchannel("A").getbbox())
    im.save(HERE / f"www/art/{key}-0.webp", quality=90, method=4)
    return {"id": key, "name": name, "move": move, "length": old["length"], "w": im.width, "h": im.height, "forms": [1], "places": words(places), "page": page, "tap": tap, "voice": voice,
            "info": story(name, words(places), *sea.FACTS[name])}


def sentence(parts):
    text = ", ".join(parts)
    return text[0].upper() + text[1:]


def animal(row):
    slugs, move, name, length, places, page, tap, voice, latin, nama, region, food, fact, fakta = row
    (move, *at), places = move.split(), words(places)
    assert move in MOVES and bool(at) == (move in ("perch", "climb")), f"{name}: movement"
    assert page in PAGES and tap in TAPS and places and set(places) <= {*PLACES}, name
    return {"id": plain(name), "name": name, "move": move, "length": float(length), **pictures(slugs, name), "places": places, "page": page, "tap": tap, "voice": voice,
            **({"at": float(at[0])} if at else {}),
            "info": story(name, places, latin, nama, region, food, fact, fakta)}


def decoration(row):
    slug, move, name, length, places = row
    return {"id": plain(name), "name": name, "move": move, "length": float(length), **pictures(slug, name), "places": words(places)}


if __name__ == "__main__":
    tree = load_tree()
    used = {s.partition("*")[0] for row in ANIMALS for s in words(row[0])}
    assert not [s for s in used if s not in DRAWN and tree[s]["extinct"]], "extinct animals stay out of the game"
    (HERE / "www/art").mkdir(parents=True, exist_ok=True)
    for old in (HERE / "www/art").glob("*.webp"):
        old.unlink()
    with ProcessPoolExecutor() as pool:
        animals, decor = [*pool.map(animal, ANIMALS), *pool.map(visitor, SEASIDE)], list(pool.map(decoration, DECOR))
    names = [r["id"] for r in animals + decor]
    assert len({*names}) == len(names), "two species share a name"
    assert not (unknown := {*COLOURS, *TURN, *ALONE} - {r["name"] for r in animals + decor}), unknown
    (HERE / "www/animals.js").write_text("// Made by art.py\n" + "".join(f"const {name} = [\n" + "".join(f"  {json.dumps(r, ensure_ascii=False)},\n" for r in part) + "];\n" for name, part in (("ANIMALS", animals), ("DECOR", decor))), encoding="utf-8")
    print(f"{len(animals)} animals, {len(decor)} decorations, {sum(p.stat().st_size for p in (HERE / 'www/art').glob('*.webp')) / 1e6:.1f} MB")
