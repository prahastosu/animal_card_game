"""Pack the 619 cards into the Tree of life page's strips: out/cards/s<k>.webp, ten 500 x 700 cards each, in the page's own order."""
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "groups"))
from _card import load_tree  # noqa: E402

SLUGS = json.loads(re.search(r"const SLUGS=(\[.*?\])", (ROOT / "old_page/index.html").read_text(encoding="utf-8"))[1])


def pack(k):
    strip = Image.new("RGB", (5000, 700), "white")
    for i, slug in enumerate(SLUGS[k * 10:k * 10 + 10]):
        card = Image.open(ROOT / f"out/{slug}.png").convert("RGBA").resize((500, 700), Image.LANCZOS)
        strip.paste(card, (i * 500, 0), card)
    strip.save(ROOT / f"out/cards/s{k}.webp", quality=65, method=6)


if __name__ == "__main__":
    assert sorted(SLUGS) == sorted(k for k, n in load_tree().items() if n["leaf"]), "page and tree.txt list different groups"
    (ROOT / "out/cards").mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor() as pool:
        list(pool.map(pack, range((len(SLUGS) + 9) // 10)))
    sizes = [p.stat().st_size for p in (ROOT / "out/cards").glob("*.webp")]
    print(f"{len(sizes)} strips, {sum(sizes) / 1e6:.1f} MB, largest {max(sizes) / 1e3:.0f} KB")
