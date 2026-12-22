"""Common toad sitting tight on the forest floor: warts, copper eye, poison gland behind it."""
from _fish import *

WART = fur("#9a7a52")
P = [(110, 236, 32), (158, 208, 54), (224, 182, 57), (282, 156, 43), (316, 152, 29)]
warts = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((120, 200, 6, "#6f5434"), (146, 176, 7, "#6f5434"), (178, 160, 6, "#6f5434"), (206, 142, 7, "#6f5434"), (160, 204, 5, "#c4a274"), (194, 184, 6, "#6f5434"), (222, 164, 5, "#c4a274"), (236, 200, 6, "#6f5434"), (132, 224, 5, "#c4a274"), (212, 214, 5, "#c4a274"), (186, 128, 4, "#c4a274"), (254, 178, 5, "#6f5434"), (290, 190, 4, "#6f5434")))
toes = lambda x, y, s, t: at(x, y, 0, "".join(f'<path d="{tube((0, 0, 6), (a * .55, b * .4 - 2, 5), (a, b, 4))}" fill="{t[1 + i % 2]}"/>' for i, (a, b) in enumerate(((-8, 6), (36, 4), (30, 9), (18, 11)))), s)
ART = f"""{ground(**FOREST)}{leaf(16, 302, 0, 1.3, "#c9803a", "#8f5522")}{leaf(430, 304, 180, 1.3, "#d99a4a", "#9a6428")}{at(396, 296, 0, '<path d="M-8 4 C-10 -20 -8 -34 -6 -44 H8 C10 -34 10 -20 8 4Z" fill="#f3e6cc"/><path d="M-40 -40 C-36 -72 36 -72 40 -40 C20 -34 -20 -34 -40 -40Z" fill="#d9452c"/><circle cx="-14" cy="-54" r="5" fill="#fff"/><circle cx="10" cy="-58" r="4" fill="#fff"/><circle cx="22" cy="-46" r="4" fill="#fff"/>')}
{toes(306, 288, 1, far(WART))}{shaded("af", tube((290, 196, 17), (312, 240, 12), (304, 284, 9)), *far(WART))}
{trunk("body", P, WART, "#e6d3ac", warts, low=1.0, deep=.42)}
{toes(188, 290, 1.25, WART)}{shaded("shin", tube((206, 250, 14), (160, 276, 13), (190, 290, 8)), *far(WART))}{shaded("thigh", tube((122, 246, 30), (164, 238, 24), (208, 246, 15)), *WART, spots([(130, 232, 5), (158, 226, 5), (182, 236, 4), (148, 252, 4)], "#6f5434"))}
{toes(264, 290, 1.1, WART)}{shaded("arm", tube((256, 214, 23), (244, 250, 16), (262, 288, 10)), *WART, spots([(254, 220, 4), (246, 244, 3.4)], "#6f5434"))}
{shaded("gland", "M232 134 C248 124 272 130 276 142 C272 152 246 154 232 148Z", *fur("#b8925c"))}{line("M344 158 C326 176 296 180 272 172", 3.8, "#54402a")}<circle cx="338" cy="142" r="2.4" fill="#54402a"/>{shaded("brow", tube((296, 126, 15), (306, 120, 16)), *WART)}{look(306, 122, 11, "#e8923c", "#54402a")}<path d="M297 122 H316" stroke="#17130d" stroke-width="7" stroke-linecap="round"/>"""
save(__file__, ART)
