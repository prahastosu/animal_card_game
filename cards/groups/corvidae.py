"""Blue jay carrying off an acorn: crest up, black necklace, barred blue wings."""
from _feather import *

BLUE = fur("#3f86cc")
bars = "".join(line(f"M{x} {y} q3 8 0 16", 3.4, "#1f3a5c") for x, y in ((-34, -10), (-48, -9), (-62, -8), (-76, -6)))
ART = f"""{bough(262, 240)}{leaf(70, 280, 150, 1.1, "#d98a3a", "#9a5a22")}{leaf(380, 262, 30, 1.2, "#c9602c", "#8a3c1a")}{leaf(410, 244, -50, 1, "#d98a3a", "#9a5a22")}
{shank("lf", (218, 222), (234, 244), (240, 266), 13, far(SNOW), "#2f2d33", 1.2, True)}
{feathers(118, 224, 158, 176, 5, 96, 17, ("#2f6aa8", "#4f94d8"))}{line("M66 226 l5 15 M48 230 l5 15 M84 224 l5 14", 4, "#1f3a5c")}{line("M22 226 l8 22", 7, "#f7f4ee")}
{shaded("body", tube((116, 222, 13), (154, 206, 35), (206, 184, 44), (246, 152, 33)), *fur("#e6e4e0"), '<path d="M90 190 C140 160 190 140 230 110 L250 130 C210 160 150 190 110 226Z" fill="#3f86cc"/>')}
{shank("l", (188, 226), (200, 248), (194, 270), 15, SNOW, "#4a484e", 1.2, True)}
{folded("w", 228, 176, -14, 142, 62, BLUE, fur("#2f6aa8"), 5, 1, bars + '<path d="M-24 14 C-44 26 -70 24 -92 8 L-88 2 C-68 14 -44 16 -26 6Z" fill="#f7f4ee"/>')}
{at(270, 114, 4, '<g transform="translate(66 12)"><path d="M-13 -4 C-14 14 -4 20 0 26 C4 20 14 14 13 -4Z" fill="#c98a3c"/><path d="M-16 -4 C-16 -16 16 -16 16 -4Z" fill="#7a5630"/></g>' + bill("b", 24, 2, 4, 44, 16, INKS, gape=10) + shaded("head", "M-30 10 C-36 -6 -44 -22 -58 -40 C-34 -40 -8 -36 12 -26 C28 -18 34 -2 26 12 C12 28 -24 30 -30 10Z", *BLUE, '<path d="M36 -10 C14 -16 -8 -10 -12 6 C-10 20 6 30 24 24 H40Z" fill="#f3f1ec"/>') + line("M-12 -12 C-22 2 -18 24 0 32 C10 34 18 32 24 26", 5, "#26242b") + line("M24 -8 L4 -6", 3.4, "#26242b") + look(8, -5, 5.2, "#2a1a14", "#26242b"))}"""
save(__file__, ART)
