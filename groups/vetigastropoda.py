"""Red abalone roaming the kelp: an ear of stone with a row of breathing holes along the rim."""
from _soft import *

RED = fur("#b8503c")
OUT = "M-128 24 C-136 -40 -76 -92 10 -92 C96 -90 142 -40 134 18 C126 70 62 94 -14 90 C-84 86 -124 66 -128 24Z"
frill = "".join(f'<path d="M0 0 C10 -6 20 -4 24 4 C16 10 6 8 0 0Z" fill="#26282b" transform="translate({140 * cos(radians(a)):.0f} {100 * sin(radians(a)):.0f}) rotate({a + (8 if i % 2 else -8)})"/>' for i, a in enumerate(range(0, 360, 9)))
swirl = line("M130 20 C112 66 40 78 -14 70 C-66 62 -84 30 -74 4 C-66 -16 -42 -22 -30 -10 C-20 2 -28 16 -40 16 M118 -30 C70 -66 0 -70 -50 -48 C-86 -30 -104 0 -100 28", 5, "#7a2c20") + line("M60 -88 C56 -50 90 -10 124 30 M-10 -92 C-14 -60 -20 -40 -30 -20 M20 88 C16 60 30 50 60 60", 9, "#6fae9c")
holes_ = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8:.0f}" fill="#241a18" stroke="#e8a08c" stroke-width="3"/>' for x, y, r in ((-88, 46, 5), (-58, 62, 6), (-22, 70, 7), (18, 70, 8), (58, 60, 9), (92, 40, 10)))
ART = f"""{floor(("#7f949c", "#6b8088", "#98abb2"))}{line("M-10 60 C80 30 160 60 240 20 C320 -10 380 30 460 10", 26, "#8a7a2c")}{line("M60 340 C120 300 240 330 330 300 C400 280 430 300 460 290", 26, "#8a7a2c")}{leaf(300, 14, 40, 1.8, "#a8963c", "#7a6a20")}{leaf(120, 312, -130, 1.6, "#a8963c", "#7a6a20")}
{at(222, 170, -14, f'''<ellipse rx="142" ry="102" fill="#3f4348"/>{frill}{line("M138 -12 C160 -26 172 -26 184 -20 M140 8 C162 6 176 12 186 22", 7, "#3f4348")}{shaded("shell", OUT, *RED, swirl + holes_ + shine("M-84 -46 C-60 -66 -30 -76 0 -78", 7, .4))}''', .98)}"""
save(__file__, ART)
