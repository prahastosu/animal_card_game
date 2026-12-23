"""Great tinamou slipping through the forest floor past its glossy turquoise eggs."""
from _feather import *

OLIVE = fur("#8d7a50")
BARK = "#4f4228"
BODY = [(118, 216, 24), (156, 190, 45), (212, 186, 50), (252, 176, 32)]
NECK = [(244, 182, 22), (272, 160, 11), (286, 120, 9), (296, 92, 9)]
egg = lambda n, x, y, r: at(x, y, r, shaded(n, "M-19 0 C-17 -16 9 -17 20 -4 C24 4 16 14 0 15 C-13 15 -20 9 -19 0Z", *fur("#2fa3a8")) + '<ellipse cx="-4" cy="-6" rx="6" ry="2.600" fill="#d9f5f3" transform="rotate(-16 -4 -6)"/>')
ART = f"""{ground(**FOREST)}{line("M70 296 C60 230 70 180 104 130 M70 296 C50 250 30 230 10 214", 4, "#5a8a38")}{leaf(100, 136, -40, 1.1)}{leaf(76, 190, -20, .9)}{leaf(68, 220, -160, 1)}{leaf(18, 220, -150, .8)}
{leaf(290, 300, 0, 1.3, "#c9803a", "#8f5522")}{leaf(420, 300, 176, 1.2, "#c9803a", "#8f5522")}{egg("e1", 336, 286, 6)}{egg("e2", 372, 284, -8)}{egg("e3", 354, 294, 2)}
{shank("lf", (208, 218), (232, 252), (226, 288), 17, far(OLIVE), "#7a8a90", 1.150)}
{puff(BODY, OLIVE, 5, f'<path d="{tube((130, 232, 10), (200, 232, 18), (256, 200, 14))}" fill="#cdbd94"/>' + "".join(line(f"M{x} {y} q8 6 16 0", 3, BARK) for x, y in ((128, 186), (150, 168), (174, 156), (200, 150), (226, 154), (122, 206), (246, 164))))}
{shank("l", (180, 222), (200, 258), (190, 291), 20, OLIVE, "#8a9aa0", 1.150)}
{folded("w", 236, 180, -10, 128, 62, fur("#7d6a42"), fur("#4f4228"), 4, 3)}
{shaded("neck", tube(*NECK), *OLIVE)}
{at(300, 86, 4, bill("b", 13, 1, 5, 30, 10, fur("#6b6058")) + shaded("head", "M-18 0 C-19 -14 2 -18 13 -10 C20 -4 20 6 12 10 C0 14 -16 12 -18 0Z", *OLIVE, '<path d="M-20 -22 H20 V-6 C8 -10 -8 -8 -20 2Z" fill="#4f4228"/>') + look(5, -2, 5.500, "#3a2414", BARK))}"""
save(__file__, ART)
