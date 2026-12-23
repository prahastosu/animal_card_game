"""Common loon with a chick riding on its checkered back, red eyes, dagger bill."""
from _feather import *

checks = "".join(f'<rect x="{x}" y="{y}" width="7" height="6" rx="1.500" fill="#f7f4ee" transform="rotate(-6 {x} {y})"/>' for r in range(4) for x, y in ((126 + r * 8 + i * 15, 190 + r * 13 + (i % 2) * 2) for i in range(10 - r)))
hills = '<path d="M0 176 C60 130 120 150 170 132 C230 112 290 156 340 138 C390 122 420 140 448 150 V220 H0Z" fill="#c4d9c0"/>'
ART = f"""{hills}{swell(188, "#b9dde3")}
{shaded("body", "M66 206 C84 182 150 168 214 172 C262 174 296 186 308 208 C314 234 280 266 210 266 C130 268 74 248 66 206Z", *INKS, checks + '<path d="M288 176 C272 200 272 240 292 270 H330 V170Z" fill="#f2efe8"/>')}
{at(160, 170, 0, shaded("chick", fuzz([(-34, 0, 9), (-10, -6, 19), (14, -10, 14)], 4) + " M-2 -26 a16 15 0 1 1 32 0 a16 15 0 1 1 -32 0Z", *fur("#6b5a50")) + bill("cb", 28, -26, 0, 14, 7, INKS) + look(18, -30, 3.400, "#1c1410", "#3a2c24"))}
{shaded("neck", tube((286, 214, 26), (300, 176, 18), (304, 140, 18), (308, 118, 20)), *("#4f6a62", "#22332f", "#141f1c"), '<path d="M270 160 H330 V178 H270Z" fill="#f2efe8"/>' + line("M286 158 v22 M293 158 v22 M300 158 v22 M307 158 v22 M314 158 v22 M321 158 v22", 3, "#22332f"))}
{at(316, 106, 0, bill("b", 22, 0, 4, 58, 18, INKS) + shaded("head", "M-30 8 C-32 -18 -10 -30 8 -26 C24 -22 30 -8 26 8 C14 20 -26 24 -30 8Z", *("#4f6a62", "#22332f", "#141f1c")) + look(10, -7, 5.500, "#d9302a", "#141f1c"))}
{swell(240, "#7fb8c4", 1)}{line("M60 268 h80 M210 284 h80 M330 266 h60 M120 306 h60", 3, "#b9dde3")}"""
save(__file__, ART)
