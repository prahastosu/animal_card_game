"""American mastodon: shaggy, low and long, with a flat forehead and thick upward tusks."""
from _mammal import *

BODY = [(78, 176, 40), (128, 162, 62), (190, 160, 64), (250, 146, 58), (290, 132, 44)]
shag = "".join(f'<path d="M{x} {y} l-7 {h} l16 {-h + 5}Z" fill="{c}"/>' for x, y, h, c in [(74 + i * 15, 208 + (i % 2) * 6, 26 + (i % 3) * 6, (STONE[1], STONE[2])[i % 2]) for i in range(15)])
HEAD = "M-40 -30 C-34 -62 0 -72 30 -62 C54 -54 60 -34 62 -12 C64 8 58 30 44 40 C20 46 -10 44 -28 30 C-44 14 -46 -12 -40 -30Z"
TRUNK = [(46, 0, 24), (62, 44, 17), (62, 92, 13), (50, 134, 10), (28, 150, 8), (18, 138, 6)]
ART = f"""{ground()}
{line("M46 160 C30 190 30 214 34 232", 6, "#766d59")}<path d="M28 226 L36 226 L42 256 L24 252Z" fill="#554d40"/>
{column("hf", (118, 210), (126, 252), (124, 287), 30, True)}{column("ff", (270, 200), (280, 248), (278, 287), 30, True)}
{shag}{trunk("body", BODY, marks=line("M110 120 q-6 24 2 46 M150 112 q-6 26 2 50 M190 112 q-6 26 2 48 M230 104 q-6 26 2 50 M130 170 q-6 20 0 36 M170 172 q-6 20 0 36 M212 168 q-6 20 0 36", 4, MARK), belly=None)}
{column("h", (92, 212), (98, 254), (94, 291), 36)}{column("f", (240, 204), (250, 250), (246, 291), 35)}
{at(322, 110, 2, at(26, 28, 0, shaded("t2", tube((0, 0, 9), (34, 40, 9), (84, 34, 7), (104, 6, 1.500)), *HORN), .92) + shaded("trunk", tube(*TRUNK), *STONE, rings(TRUNK, 4, 1, MARK, 12)) + shaded("head", HEAD, *STONE) + shaded("ear", "M-26 -26 C-4 -34 8 -18 4 6 C0 26 -14 40 -24 32 C-38 20 -42 -14 -26 -26Z", "#a39982", "#8c826c", "#665d4b") + shaded("t1", tube((22, 36, 12), (52, 78, 11), (100, 74, 8), (116, 40, 1.500)), *HORN) + '<path d="M6 30 C16 18 34 22 38 36 C32 48 14 46 6 30Z" fill="#a39982"/>' + eye(30, -14, 5), .95)}"""
save(__file__, ART)
