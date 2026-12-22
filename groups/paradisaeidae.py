"""Greater bird-of-paradise leaning into its dance under a fountain of golden plumes."""
from _feather import *

MAROON = fur("#8a4030")
spray = "".join(line(f"M172 176 C{140 - i * 7} {110 - i * 4} {110 - i * 10} {50 + i * 10} {116 - i * 11} {34 + i * 19}", 9 - i * .3, ("#f7c93c", "#f5dc8a", "#f9ecc0")[i % 3]) for i in range(11))
ART = f"""{bough(238, 262)}{leaf(410, 270, -50, 1.2)}{leaf(36, 250, 100, 1.2)}
{line("M170 196 C110 230 80 270 60 330 M176 200 C130 240 110 280 104 330", 3, "#4a2c22")}{feathers(170, 192, 138, 160, 4, 74, 15, ("#6b3024", "#8a4030"))}{spray}
{shank("lf", (232, 212), (246, 232), (256, 258), 13, far(MAROON), "#7a5a50", 1.3, True)}
{shaded("body", tube((158, 190, 14), (190, 184, 33), (232, 178, 40), (270, 164, 29)), *MAROON)}{shank("l", (204, 214), (212, 234), (206, 257), 15, MAROON, "#9a7a6c", 1.3, True)}
{folded("w", 254, 174, 16, 128, 52, fur("#a85440"), fur("#6b3024"), 5, 2)}
{at(292, 144, 16, bill("b", 24, 4, 2, 40, 16, fur("#a9c0d0")) + shaded("head", "M-34 8 C-36 -20 -10 -32 12 -26 C28 -18 34 0 24 16 C10 30 -28 30 -34 8Z", *fur("#f7d04c"), '<path d="M36 -4 C20 -4 8 0 -2 6 C-14 14 -12 30 0 40 H40Z" fill="#1f7a4c"/><path d="M36 -14 C28 -14 22 -8 20 0 C22 6 28 6 36 6Z" fill="#123a28"/>') + look(10, -8, 5.5, "#f5e27a", "#5a3a14"))}"""
save(__file__, ART)
