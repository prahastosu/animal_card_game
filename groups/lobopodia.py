"""Hallucigenia, once drawn upside down: clawed legs below, a double row of spikes on top."""
from _soft import *

P = [(56, 150, 8), (94, 168, 13), (160, 172, 15), (230, 166, 15), (296, 164, 14), (340, 140, 11), (366, 112, 11), (388, 102, 13)]
s = smooth(P)
xs = s[4:42:6]
spike_ = lambda x, y, dx, c, k: f'<path d="M{x - 8:.0f} {y:.0f} C{x - 6 + dx * .3:.0f} {y - 50:.0f} {x + dx * .7:.0f} {y - 84:.0f} {x + dx:.0f} {y - 112:.0f} C{x + dx * .7 + 8:.0f} {y - 80:.0f} {x + 10:.0f} {y - 40:.0f} {x + 9:.0f} {y:.0f}Z" fill="{c}"/>'
legs_ = lambda dx, c, bend: "".join(line(f"M{x + dx:.0f} {y + 6:.0f} C{x + dx + bend:.0f} {y + 40:.0f} {x + dx - bend:.0f} {y + 78:.0f} {x + dx + 4:.0f} 290", 11, c) + line(f"M{x + dx + 4:.0f} 290 q8 2 11 8 M{x + dx + 2:.0f} 291 q-2 6 2 10", 4, "#4a4030") for x, y, *_ in xs)
ART = f"""{sea(22)}{bubbles(420, 180)}{ground(tufts=())}{"".join(spike_(x + 12, y, -26, "#a39982", 0) for x, y, *_ in xs)}{legs_(16, "#8c826c", 9)}{line("M334 144 C340 176 352 190 366 194 M352 126 C362 154 376 164 390 164 M348 134 C354 164 364 176 378 180", 5, "#a39982")}
{shaded("body", tube(*P), *STONE, rings(P, 3, 1, "#8c826c", 4, 46))}{"".join(spike_(x, y - 4, -34, "#d9d2c3", 1) + f'<ellipse cx="{x:.0f}" cy="{y - 5:.0f}" rx="12" ry="6" fill="#766d59"/>' for x, y, *_ in xs)}{legs_(0, "#b7ad9b", 12)}<circle cx="388" cy="96" r="4" fill="#2b241a"/>{line("M394 108 q5 2 8 -1", 3, "#4a4030")}{at(70, 304, 0, '<path d="M-26 6 C-22 -14 22 -14 26 6Z" fill="#8c826c"/>' + line("M-12 2 l4 -10 M0 2 v-12 M12 2 l-4 -10", 2.4, "#d9d2c3"))}"""
save(__file__, ART)
