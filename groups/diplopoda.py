"""Giant African millipede trundling up a log on some two hundred legs."""
from _bug import *

DUSK = ("#8a7f86", "#463c44", "#261f26")
P = [(34, 250, 9), (84, 234, 20), (150, 238, 22), (214, 222, 22), (270, 178, 22), (330, 144, 22), (376, 150, 20)]
s = smooth(P)
ART = f"""{ground(**FOREST)}{shaded("log", "M-10 282 C60 262 180 278 240 256 C300 226 330 190 380 188 C410 188 430 200 458 196 V343 H-10Z", *fur("#8a6844"), line("M60 300 h80 M200 300 q60 -10 90 -40 M330 250 q40 -20 90 -14 M270 318 h90", 4, "#6b4c2e"))}
{line(" ".join(f"M{x:.0f} {y:.0f} L{x - nx * (r + 13) + ny * 5 * sin(i * .8):.0f} {y - ny * (r + 13) - nx * 5 * sin(i * .8):.0f}" for i, (x, y, r, nx, ny) in enumerate(smooth(P, 18)[8:102])), 4, "#d9783c")}
{shaded("body", tube(*P), *DUSK, line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} Q{x + ny * 6:.0f} {y - nx * 6:.0f} {x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in s[4:56:2]), 3, "#c9743c") + shine("M" + " L".join(f"{x + nx * r * .5:.0f} {y + ny * r * .5:.0f}" for x, y, r, nx, ny in s[8:56]), 5, .3))}
{oval("head", 384, 158, 17, 19, DUSK)}{line("M394 150 C408 146 414 154 412 166 M390 166 C402 170 406 180 400 190", 5, "#d9783c")}{facet(388, 150, 4, 4, "#f7e6d3")}"""
save(__file__, ART)
