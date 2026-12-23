"""Paradise tanager hopping down a twig after berries: seven colours on one small bird."""
from _feather import *

COBALT = fur("#2f6fd0")
berries = "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#6b3f9a"/><circle cx="{x - 4}" cy="{y - 4}" r="3.6" fill="#a88fd0"/>' for x, y in ((352, 224), (374, 236), (350, 248), (376, 262), (358, 274)))
scales = "".join(line(f"M{x} {y} q6 6 12 0", 2.4, "#4f9a2c") for x, y in ((-22, -10), (-8, -16), (6, -20), (-26, 2), (-14, -4), (-20, 12), (-8, 8)))
ART = f"""{bough(196, 250)}{line("M352 240 V214 M360 232 L364 216", 3, "#6b4e34")}{berries}{leaf(396, 246, -50, 1.3)}{leaf(420, 262, 20, 1.1)}{leaf(50, 214, 110, 1.2)}{leaf(80, 198, -110, .9)}
{shank("lf", (216, 192), (228, 212), (240, 232), 13, far(COBALT), "#3a3a42", 1.25, True)}
{feathers(108, 140, 176, 198, 4, 64, 15, ("#26242b", "#3a3842"))}
{shaded("body", tube((106, 142, 13), (142, 144, 34), (194, 154, 43), (240, 158, 32)), *fur("#3fb4dc"), '<path d="M80 100 H190 C170 124 150 140 110 156 H80Z" fill="#f7c92c"/><path d="M130 90 H180 C170 116 150 134 124 144Z" fill="#e0352c"/><path d="M170 90 H270 V130 C230 128 190 126 160 150Z" fill="#26242b"/><path d="M226 176 C240 170 258 172 280 160 V210 H220Z" fill="#7a4fc4"/>')}
{shank("l", (184, 196), (192, 212), (188, 228), 15, COBALT, "#55555e", 1.25, True)}
{folded("w", 226, 150, 12, 122, 54, INKS, INKS, 5, 1, '<path d="M-14 -16 C-34 -24 -54 -20 -66 -8 C-52 0 -30 2 -14 -4Z" fill="#2f6fd0"/>')}
{at(268, 144, 22, bill("b", 28, 2, 4, 26, 16, INKS) + shaded("head", "M-34 6 C-36 -22 -10 -34 14 -28 C32 -20 36 -2 26 14 C12 28 -28 28 -34 6Z", *fur("#9ad83c"), scales + '<path d="M40 -16 C28 -18 22 -8 24 6 L18 16 C6 20 -8 24 -16 40 H40Z" fill="#7a4fc4"/><path d="M40 -14 C30 -14 26 -4 26 4 H40Z" fill="#26242b"/>') + look(10, -7, 5.5, "#2a1a14", "#26242b"))}"""
save(__file__, ART)
