"""Three-toed sloth hanging under a branch: hooked claws, mask, permanent smile, algae-green tint."""
from _mammal import *

FUR = fur("#a89878")
MOSS = "#8fa06a"
BODY = [(140, 214, 40), (186, 226, 48), (240, 222, 46), (280, 204, 34)]
hooks = lambda x, y: "".join(f'<path d="M{x + i * 8} {y} C{x + i * 8 - 4} {y - 22} {x + i * 8 + 6} {y - 34} {x + i * 8 + 18} {y - 26} C{x + i * 8 + 8} {y - 26} {x + i * 8 + 5} {y - 14} {x + i * 8 + 7} {y}Z" fill="#efe2c4" stroke="#a8946c" stroke-width="1.500"/>' for i in range(3))
BRANCH = "M0 78 C110 62 200 84 300 70 C360 62 410 48 448 40 V68 C410 78 360 92 300 100 C200 112 110 92 0 108Z"
ART = f"""{shaded("fh", tube((166, 200, 20), (186, 150, 15), (178, 112, 11)), *far(FUR))}{shaded("fa", tube((286, 190, 17), (330, 142, 13), (334, 104, 10)), *far(FUR))}
{shaded("branch", BRANCH, "#a5814f", "#86643c", "#5f4526", line("M30 92 q60 -10 120 2 M210 94 q50 4 90 -8 M340 80 q30 -4 60 -14", 2.500, "#6f4f31"))}{leaf(60, 76, -60, 1)}{leaf(236, 78, -110, .9)}{leaf(410, 50, -70, 1)}{leaf(28, 100, 80, .9)}
{shaded("body", tube(*BODY), *FUR, f'<path d="M110 236 C170 262 250 262 310 226 V290 H110Z" fill="{MOSS}" fill-opacity=".7"/>')}
{shaded("h", tube((136, 206, 30), (118, 150, 19), (130, 100, 13)), *FUR)}{hooks(120, 98)}
{shaded("a", tube((272, 196, 25), (262, 140, 17), (276, 98, 12)), *FUR)}{hooks(265, 94)}
{at(320, 204, -6, shaded("head", "M0 -44 C28 -44 44 -24 44 0 C44 26 26 42 0 42 C-28 42 -44 24 -44 0 C-44 -24 -28 -44 0 -44Z", *FUR, '<path d="M4 -28 C28 -30 40 -14 38 4 C36 24 20 34 4 34 C-14 34 -30 22 -30 4 C-30 -14 -18 -28 4 -28Z" fill="#f0e2c4"/><path d="M-34 6 C-24 -10 -10 -12 -4 0 C-10 10 -24 14 -34 6Z M44 6 C32 -10 20 -12 14 0 C20 10 34 14 44 6Z" fill="#5d4a36"/>') + look(-13, 0, 4.800, "#2a1c12", "#2a1c12") + look(23, 0, 4.800, "#2a1c12", "#2a1c12") + nose(5, 10, 8, "#3a2a20") + line("M-12 20 Q5 34 22 20", 2.600, "#4a3626"))}"""
save(__file__, ART)
