"""Yi qi gliding, seen from below: skin wings held out by a long wrist rod, small feathered body."""
from _card import STONE, save, shaded, tube
from _theropod import CREAM, claw, eye, feathers, fuzz, line

BODY = [(224, 268, 4), (224, 236, 10), (224, 200, 24), (224, 164, 26), (224, 134, 16), (224, 116, 12)]
WING = "M236 142 C256 122 282 104 306 96 L330 76 C350 66 376 62 404 66 C416 98 420 134 414 170 C392 162 370 166 350 186 C330 182 306 192 288 214 C272 208 254 210 238 220Z"
HEAD = "M224 60 C242 60 252 76 250 94 C248 108 238 114 234 122 C230 130 218 130 214 122 C210 114 200 108 198 94 C196 76 206 60 224 60Z"
bones = (line("M236 146 C256 134 280 118 304 100", 13, "#857b67") + line("M304 100 L352 72 L402 68", 5, "#857b67") + line("M304 100 C336 116 376 142 412 168", 6, "#857b67")
         + line("M304 100 L364 90", 4, "#857b67") + line("M304 104 C312 134 330 162 350 184 M300 106 C294 140 290 176 288 210", 2.4, "#968d7b"))
wing = (shaded("wing", WING, "#d9d2c4", "#c6beae", "#aaa18f") + bones + claw(364, 90, 10, 10, 3) + claw(402, 68, 10, 12, 3)
        + shaded("limb", tube((240, 212, 11), (262, 236, 7), (252, 262, 4), (264, 280, 3.5)), *STONE)
        + "".join(claw(264, 280, a, 11, 3) for a in (30, 62, 94)))
ART = f"""<g fill="none" stroke="#dcd7ce" stroke-width="5" stroke-linecap="round"><path d="M22 60 h54 M44 76 h40 M352 284 h60 M330 300 h44 M36 272 h44"/></g>
<g transform="rotate(-14 224 170)">
{feathers(224, 262, 74, 106, 4, 66, 9)}
<g id="half">{wing}</g><use href="#half" transform="matrix(-1 0 0 1 448 0)"/>
{shaded("body", fuzz(BODY, 5), *STONE, f'<path d="{tube((224, 226, 5), (224, 190, 14), (224, 150, 13), (224, 120, 7))}" fill="{CREAM}"/>')}
{feathers(224, 74, -118, -62, 7, 34, 6)}
{shaded("head", HEAD, *STONE, '<path d="M206 102 C214 92 234 92 242 102 L234 130 H214Z" fill="#d6cdb9"/>')}
<g id="eye">{eye(238, 90, 5.4, False)}</g><use href="#eye" transform="matrix(-1 0 0 1 448 0)"/><circle cx="221" cy="117" r="1.300" fill="#2f2a1e"/><circle cx="227" cy="117" r="1.300" fill="#2f2a1e"/>{line("M216 122 Q224 127 232 122", 2)}
</g>"""
save(__file__, ART)
