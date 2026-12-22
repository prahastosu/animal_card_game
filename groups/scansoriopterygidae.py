"""Yi qi gliding, seen from below with its head turned: skin wings held out by a long wrist rod, small feathered body."""
from _card import STONE, save, shaded, tube
from _theropod import CREAM, at, claw, eye, feathers, fuzz, line

BODY = [(224, 268, 4), (224, 236, 10), (224, 200, 24), (224, 164, 26), (224, 130, 15), (224, 100, 11), (228, 78, 10)]
WING = "M236 142 C256 122 282 104 306 96 L330 76 C350 66 376 62 404 66 C416 98 420 134 414 170 C392 162 370 166 350 186 C330 182 306 192 288 214 C272 208 254 210 238 220Z"
HEAD = "M-14 -10 C-10 -28 10 -32 24 -24 C36 -18 46 -8 54 0 C57 5 53 9 46 9 C32 11 18 16 4 16 C-10 14 -16 4 -14 -10Z"
bones = (line("M236 146 C256 134 280 118 304 100", 13, "#857b67") + line("M304 100 L352 72 L402 68", 5, "#857b67") + line("M304 100 C336 116 376 142 412 168", 6, "#857b67")
         + line("M304 100 L364 90", 4, "#857b67") + line("M304 104 C312 134 330 162 350 184 M300 106 C294 140 290 176 288 210", 2.4, "#968d7b"))
wing = (shaded("wing", WING, "#d9d2c4", "#c6beae", "#aaa18f") + bones + claw(364, 90, 10, 10, 3) + claw(402, 68, 10, 12, 3)
        + shaded("limb", tube((240, 212, 11), (262, 236, 7), (252, 262, 4), (264, 280, 3.5)), *STONE)
        + "".join(claw(264, 280, a, 11, 3) for a in (30, 62, 94)))
ART = f"""<g fill="none" stroke="#dcd7ce" stroke-width="5" stroke-linecap="round"><path d="M22 60 h54 M44 76 h40 M352 284 h60 M330 300 h44 M36 272 h44"/></g>
<g transform="translate(12 14) rotate(26 224 170) scale(.93)">
{feathers(224, 262, 74, 106, 4, 66, 9)}
<g id="half">{wing}</g><use href="#half" transform="matrix(-1 0 0 1 448 0)"/>
{shaded("body", fuzz(BODY, 5), *STONE, f'<path d="{tube((224, 226, 5), (224, 190, 14), (224, 150, 13), (224, 120, 7))}" fill="{CREAM}"/>')}
</g>
{at(272, 82, 6, feathers(-2, -12, 172, 244, 7, 36, 7) + shaded("head", HEAD, *STONE, '<path d="M-20 8 C10 2 30 4 60 4 V24 H-20Z" fill="#d6cdb9"/>') + line("M48 7 C36 8 26 9 16 8", 2.2) + eye(16, -8, 6) + '<ellipse cx="46" cy="0" rx="2" ry="1.300" fill="#2f2a1e"/>', 1.05)}"""
save(__file__, ART)
