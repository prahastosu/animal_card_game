"""Pink Amazon river dolphin gliding through a flooded forest: long beak, bendy neck, big paddles."""
from _mammal import *

PINKS = fur("#e39aa2")
BODY = [(82, 222, 10), (116, 204, 24), (172, 178, 41), (236, 166, 45), (288, 176, 36), (316, 190, 28)]
FL = "M-6 -14 C20 -20 48 -6 58 16 C48 26 28 22 14 18 C2 18 -8 12 -6 -14Z"
trees = "".join(shaded(f"t{x}", f"M{x} -10 H{x + w} C{x + w - 4} 100 {x + w} 200 {x + w + 14} 270 C{x + w + 24} 300 {x + w + 40} 312 {x + w + 60} 350 H{x - 50} C{x - 24} 310 {x - 8} 250 {x} 200Z", "#8a9a72", "#6b7d58", "#4c5c40") for x, w in ((36, 34), (372, 40)))
ART = f"""{sea(34, "#b9cf9f", "#f3f8ea")}{trees}<path d="M0 306 C120 292 300 306 448 296 V333 H0Z" fill="#8a7a4c"/>{leaf(190, 30, 20, .9)}{leaf(260, 36, 160, .9)}
{at(84, 222, -14, shaded("fl", "M8 -8 C-10 -14 -30 -34 -54 -36 C-54 -20 -44 -8 -32 2 C-42 14 -48 28 -46 40 C-26 32 -6 16 10 8Z", *PINKS))}
{at(270, 206, 76, shaded("f2", FL, *far(PINKS)), .9)}<path d="M176 142 C184 126 204 120 222 124 L232 130Z" fill="#c97f88"/>
{at(334, 200, 20, shaded("low", "M-10 4 C20 10 56 12 84 10 C90 14 86 20 78 20 C48 24 10 24 -14 18Z", *fur("#d38a92")) + shaded("up", "M-12 -14 C16 -8 54 -2 84 2 C90 6 88 12 80 12 C48 12 14 12 -12 10Z", *PINKS))}
{trunk("body", BODY, PINKS, "#f3c4c6", low=1.0)}{at(322, 176, 14, shaded("melon", "M-26 2 C-26 -20 -4 -28 12 -20 C22 -14 24 2 20 14 C8 24 -14 24 -26 14Z", *PINKS))}
{line("M412 230 C382 220 354 212 332 208 C326 206 322 202 320 198", 2.600, "#a35c66")}{look(318, 184, 4, "#1c1614", "#b86f79")}
{at(276, 204, 56, shaded("f1", FL, *PINKS, line("M10 -4 L44 14 M10 4 L34 16", 2.200, "#c97f88")), 1.05)}{bubbles(396, 176, "#f3f8ea")}{fish("p1", 150, 270, 178, .7, fur("#d9a441"))}{fish("p2", 196, 286, 184, .6, fur("#d9a441"))}"""
save(__file__, ART)
