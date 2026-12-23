"""Atlantic puffin back from the sea with a beak full of sand eels."""
from _feather import *

eels = "".join(at(332 + i * 7, 128 - i * 1.500, 78 + i * 7, '<path d="M-24 0 C-12 -6 14 -6 26 0 L32 -5 V5 L26 0 C14 6 -12 6 -24 0Z" fill="#b9c9d4"/><path d="M-22 1 C-8 5 12 5 26 1" stroke="#7f95a4" stroke-width="2" fill="none"/>', .95) for i in range(5))
ART = f"""{swell(236, "#9fd0d8")}{shaded("cliff", "M-10 266 C60 252 260 250 330 262 C356 272 356 310 364 350 H-10Z", "#8fb85c", "#6f9c45", "#4d7a2c", '<path d="M-10 282 C80 274 240 272 380 284 V350 H-10Z" fill="#8f7a68"/>' + line("M60 302 h50 M200 312 h60 M130 326 h40", 3, "#6b5a4c"))}{"".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#e88ab0"/><circle cx="{x}" cy="{y}" r="2" fill="#f7d56a"/>' for x, y in ((40, 256), (62, 250), (52, 264), (302, 256), (322, 262)))}
{shank("lf", (224, 226), (234, 244), (238, 262), 13, far(SNOW), "#d9652a", 1.500)}
{feathers(150, 232, 140, 172, 5, 38, 16, ("#2f2d33", "#454249"))}
{shaded("body", tube((152, 230, 24), (182, 210, 43), (216, 170, 45), (240, 126, 33)), *INKS, '<path d="M276 140 C250 150 226 180 214 214 C208 232 214 250 224 262 L300 240 V130Z" fill="#f7f4ee"/>')}
{shank("l", (196, 234), (206, 248), (204, 266), 15, SNOW, "#f07a32", 1.500)}
{folded("w", 204, 172, -48, 124, 50, fur("#3a383f"), INKS, 4, 2)}
{eels}{at(258, 92, 4, shaded("bill", "M20 -30 C46 -34 74 -14 80 12 C82 22 76 26 68 24 C50 28 34 26 20 24Z", *fur("#e8652a"), '<path d="M10 -40 H34 C42 -20 42 6 34 34 H10Z" fill="#4a5a78"/><path d="M34 -36 C44 -18 44 8 36 34 L42 34 C50 8 50 -16 40 -36Z" fill="#f7dc8a"/><path d="M54 -34 C62 -14 62 8 56 34" stroke="#f7dc8a" stroke-width="4" fill="none"/>') + line("M78 14 C60 12 40 8 26 6", 2.600, "#7a2f18") + shaded("head", "M-38 6 C-42 -26 -14 -42 12 -36 C30 -30 34 -8 28 14 C18 34 -30 38 -38 6Z", *INKS, '<path d="M34 -30 C10 -30 -18 -20 -22 2 C-18 22 8 28 34 24Z" fill="#f2efe8"/>') + '<path d="M2 -20 L18 -8 L2 0 L-8 -8Z" fill="#8a96a4"/>' + look(5, -9, 5, "#5a3418", "#d9472e") + '<circle cx="22" cy="12" r="5" fill="#f0b23c"/>')}"""
save(__file__, ART)
