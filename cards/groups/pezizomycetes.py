"""Morels standing in spring leaves with a black truffle, cut to show its marbling, hidden underneath."""
from _germ import *


def morel(n, x, y, s):
    pits = "".join(f'<path d="M{a} {b - 15} C{a + 11} {b - 11} {a + 10} {b + 10} {a} {b + 14} C{a - 10} {b + 10} {a - 11} {b - 11} {a} {b - 15}Z" fill="#5f3f24"/>' for j, b in enumerate(range(-172, -40, 29)) for a in range(-64 + (j % 2) * 14, 70, 28))
    return at(x, y, 0, shaded(n + "s", "M-26 -60 H26 C24 -30 30 -10 34 6 C20 14 -20 14 -34 6 C-30 -10 -24 -30 -26 -60Z", *fur("#f3e3c0")) + shaded(n, "M0 -196 C34 -190 58 -132 54 -84 C52 -58 28 -44 0 -44 C-28 -44 -52 -58 -54 -84 C-58 -132 -34 -190 0 -196Z", *fur("#d0a05c"), pits), s)


truf = shaded("tr", lobes(318, 268, 46, 9, .035, .9), *fur("#4a3a34"), grains(318, 268, 40, 34, 34, 3.4, "#2f2420"))
half = f'<path d="{lobes(400, 282, 36, 7, .04, .9)}" fill="#3a2c28"/><path d="{lobes(400, 282, 30, 7, .04, .9)}" fill="#6f5648"/>' + line("M378 274 C388 264 392 284 402 272 C410 262 414 276 424 270 M376 290 C386 282 394 300 404 290 C412 282 418 294 426 288 M392 260 C398 266 404 258 410 262 M394 304 C400 298 408 306 414 300", 3.4, "#f0dfc8")
top = "M0 214 C120 200 320 206 448 216"
ART = f"""{close("#dfe8d0", "#eef4e4")}{line("M400 214 C396 140 404 60 396 -10", 46, "#8a7058")}<path d="{top} V333 H0Z" fill="#6f5240"/>{line("M400 214 C390 250 360 236 340 244 M404 214 C420 240 430 236 456 250", 13, "#8a7058")}{morel("m1", 146, 212, 1.02)}{morel("m2", 254, 210, .66)}{morel("m3", 52, 214, .56)}<path d="M0 214 C120 200 320 206 448 216 V232 C320 222 120 218 0 230Z" fill="#6f9c45"/>{foliage(96, 226, 70, 50, 24, "#c9803c", "oval", 3)}{foliage(210, 230, -60, 46, 22, "#d99c4c", "oval", 3)}{foliage(300, 222, 80, 46, 22, "#c9803c", "oval", 3)}{truf}{half}"""
save(__file__, ART)
