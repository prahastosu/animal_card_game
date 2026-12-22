"""Porcupinefish blown up into a spiky ball: try swallowing that."""
from _fish import *

SAND_ = fur("#e0b45c")
spk = "".join(at(round(218 + 104 * cos(radians(a)), 1), round(170 + 98 * sin(radians(a)), 1), a, '<path d="M-6 -7 L26 0 L-6 7Z" fill="#c9974a"/>') for a in range(0, 360, 15) if not (a < 16 or a > 344 or 172 < a < 188))
inner = "".join(f'<path d="M{x - 6} {y + 4} L{x - 15} {y - 13} L{x + 5} {y - 3}Z" fill="{c}"/>' for x, y, c in ((160, 120, "#a8783a"), (196, 104, "#a8783a"), (236, 104, "#a8783a"), (178, 146, "#a8783a"), (218, 136, "#a8783a"), (148, 166, "#a8783a"), (188, 178, "#a8783a"), (166, 214, "#d9c49a"), (204, 222, "#d9c49a"), (242, 230, "#d9c49a"), (184, 246, "#d9c49a"), (222, 254, "#d9c49a")))
ART = f"""{ripples((30, 50), (340, 40))}{bed()}{weed(30, 110)}{weed(420, 130)}{fan("t", 122, 170, 180, 46, 48, far(SAND_), 5)}{fan("d", 156, 88, 224, 34, 36, far(SAND_), 4)}{fan("a", 150, 246, 144, 32, 34, far(SAND_), 4)}{spk}
{shaded("body", "M218 70 C280 70 324 112 324 168 C324 226 280 270 218 270 C156 270 112 226 112 170 C112 112 156 70 218 70Z", *SAND_, '<path d="M100 196 C160 216 270 220 340 190 V290 H100Z" fill="#fbf3e0"/>' + spots([(140, 140, 7), (176, 116, 8), (214, 94, 7), (200, 156, 8), (240, 122, 7), (160, 184, 7), (232, 176, 6)], "#8a5f2c") + inner)}
{fan("p", 226, 184, 150, 44, 44, fur("#f0cc84"), 5)}{shaded("mouth", "M308 158 C324 152 340 158 342 170 C342 184 326 190 308 184 C302 176 302 166 308 158Z", *fur("#e8c48c"))}<path d="M326 166 H342 V177 H326Z" fill="#fff" stroke="#8a5f2c" stroke-width="2"/>{line("M320 171 H342", 2.4, "#8a5f2c")}{look(284, 134, 17, "#f7f0d0", "#8a5f2c")}{bubbles(376, 140, "#ffffff")}"""
save(__file__, ART)
