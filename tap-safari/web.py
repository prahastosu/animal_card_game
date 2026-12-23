"""Copy the game to out/web with its 300-odd pictures packed into a few script files, for hosts that take only a limited number of files (a claude.ai artifact: 256)."""
import json
import shutil
from base64 import b64encode
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT, PACKS = HERE / "out/web", 8  # several packs, because one file may not hold hundreds of pictures

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    art = sorted((HERE / "www/art").glob("*.webp"))
    for n in range(PACKS):
        pack = {f"art/{p.name}": "data:image/webp;base64," + b64encode(p.read_bytes()).decode() for p in art[n::PACKS]}
        (OUT / f"art{n}.js").write_text(f"Object.assign(window.ART ||= {{}}, {json.dumps(pack)});\n")
    page, tag = (HERE / "www/index.html").read_text(encoding="utf-8"), '<script src="animals.js"></script>'
    assert page.count(tag) == 1
    (OUT / "index.html").write_text(page.replace(tag, "".join(f'<script src="art{n}.js"></script>' for n in range(PACKS)) + tag), encoding="utf-8")
    for name in ("animals.js", "game.js"):
        shutil.copy(HERE / "www" / name, OUT)
    print(f"{len(art)} pictures, {sum(p.stat().st_size for p in OUT.iterdir()) / 1e6:.1f} MB in {len([*OUT.iterdir()])} files")
