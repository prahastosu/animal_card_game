"""Yellow tube sponges on the reef: no mouth, no gut, just water pumped through a thousand holes."""
from _soft import *

YEL = fur("#f0b82c")


def pipe(n, x, h, w, lean):
    top = 300 - h
    holes = spots([(x + lean * (300 - y) / h + dx * w * .55, y, 4) for i, y in enumerate(range(int(top) + 34, 296, 24)) for dx in ((-.7, .5) if i % 2 else (-.1, .9))], "#b8801c")
    return shaded(n, tube((x, 320, w * .8), (x + lean * .4, 300 - h * .4, w), (x + lean, top, w * .95)), *YEL, holes) + f'<ellipse cx="{x + lean}" cy="{top - w * .55:.0f}" rx="{w * .72:.0f}" ry="{w * .34:.0f}" fill="#7a4f14"/>'


ART = f"""{water("#8fd0e0", "#7cc0d3")}{ripples((40, 40), (330, 50))}{coral(400, 306, 1.4, "#e88ab0")}{bed()}{pipe("d", 300, 150, 26, 26)}{pipe("a", 150, 176, 30, -34)}{pipe("b", 224, 226, 36, 8)}{pipe("c", 184, 92, 24, -6)}{pipe("e", 268, 84, 22, 8)}
{line("M232 34 q-10 -10 0 -20 M116 78 q-10 -10 0 -20 M326 104 q10 -10 0 -20", 4, "#ffffff")}{fish("f1", 62, 104, 8, .9, fur("#5f6fd9"))}{fish("f2", 376, 150, 186, .9, fur("#5f6fd9"))}{fish("f3", 44, 146, 4, .6, fur("#5f6fd9"))}"""
save(__file__, ART)
