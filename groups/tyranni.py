"""Indian pitta hopping through leaf litter: a jewel box of nine colours on long legs."""
from _feather import *

GREEN = fur("#3f9a5c")
BUFF = fur("#f0c98a")
ART = f"""{ground(**FOREST)}{leaf(40, 304, -10, 1.3, "#c9803a", "#8f5522")}{leaf(330, 306, 176, 1.3, "#d99a4a", "#9a6428")}{leaf(414, 300, 200, 1.2, "#c9803a", "#8f5522")}
{shank("lf", (214, 214), (238, 250), (246, 288), 15, far(BUFF), "#c98a80", 1.2)}
{feathers(124, 200, 160, 182, 4, 34, 17, ("#26242b", "#3fa8dc"))}
{shaded("body", tube((122, 200, 17), (158, 188, 40), (206, 172, 49), (244, 142, 35)), *BUFF, '<path d="M90 230 C120 214 160 218 190 236 L150 260 H90Z" fill="#e0402c"/><path d="M100 160 C150 130 200 118 240 108 L250 130 C200 140 150 170 110 200Z" fill="#3f9a5c"/>')}
{shank("l", (188, 218), (204, 254), (194, 291), 18, BUFF, "#e0a094", 1.2)}
{folded("w", 230, 162, -14, 134, 64, GREEN, INKS, 4, 2, '<path d="M-44 -34 C-28 -22 -28 -2 -40 14 C-54 14 -66 4 -70 -10 C-62 -24 -54 -32 -44 -34Z" fill="#4fc4ec"/>')}
{at(262, 106, 4, bill("b", 28, 4, 6, 32, 17, fur("#d9643a")) + shaded("head", "M-38 8 C-40 -22 -12 -38 14 -30 C32 -22 38 -2 28 14 C14 30 -32 32 -38 8Z", *BUFF, '<path d="M-44 -6 C-20 -10 10 -12 40 -6 V6 C16 10 -14 14 -44 16Z" fill="#26242b"/><path d="M-10 -46 C-22 -34 -36 -26 -46 -14 L-40 -8 C-20 -18 4 -26 20 -34Z" fill="#26242b"/><path d="M-20 -14 C0 -20 20 -20 36 -10 L34 -6 C16 -12 -4 -12 -22 -8Z" fill="#f7f4ee"/><path d="M0 18 C14 14 26 12 36 8 V40 H-10Z" fill="#f7f4ee"/>') + look(12, -3, 5.5, "#4a2c1c", "#0f0e12"))}"""
save(__file__, ART)
