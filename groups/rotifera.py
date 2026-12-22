"""Bdelloid rotifer anchored by its toes, two wheels of hairs whirling food into a grinding jaw."""
from _soft import *

GL = ("#f7fbe6", "#d3e6b0", "#9cb87c")
P = [(150, 300, 9), (168, 262, 14), (196, 214, 34), (232, 152, 40), (262, 104, 28)]
wheel = lambda x, y, r: at(x, y, r, '<ellipse rx="36" ry="13" fill="#eef7d6" stroke="#9cb87c" stroke-width="4"/>' + line(" ".join(f"M{34 * cos(radians(a)):.0f} {12 * sin(radians(a)):.0f} q{8 * cos(radians(a)) + 8:.0f} {-12 + 6 * sin(radians(a)):.0f} {20 * cos(radians(a)) + 4:.0f} {-14 + 14 * sin(radians(a)):.0f}" for a in range(0, 360, 24)), 3, "#6f9c8c"))
ART = f"""{water("#c4e3ea")}{line("M-10 320 C120 290 260 330 460 296", 22, "#6fa35c")}{line("M-10 314 C120 284 260 324 460 290", 5, "#9cc97c")}{line("M150 300 l-16 14 M152 302 l0 18 M156 300 l14 14", 7, "#9cb87c")}
{line("M348 44 q24 4 22 26 q-4 20 -24 14 M150 48 q-26 6 -22 28 q6 18 24 12", 4, "#ffffff")}{line("M236 92 C226 70 218 60 206 54 M286 96 C300 84 312 80 324 82", 20, "#d3e6b0")}{shaded("body", tube(*P), *GL)}
<g opacity=".85">{line("M262 104 C254 128 246 144 238 160", 9, "#c98a5c")}<ellipse cx="236" cy="166" rx="16" ry="15" fill="#e0785c"/>{line("M228 160 q8 8 16 0 M228 172 q8 -8 16 0", 3, "#fff")}{shaded("gut", tube((230, 182, 10), (206, 222, 17), (184, 252, 9)), *fur("#7fae3c"))}</g>{line("M176 246 l26 14 M162 270 l22 10 M154 286 l16 6", 3, "#9cb87c")}{oval("egg", 238, 216, 14, 19, fur("#f3dca0"), rot=30)}
{wheel(202, 46, -18)}{wheel(330, 76, 34)}{facet(262, 96, 5, 5, "#c9281c")}{facet(276, 104, 5, 5, "#c9281c")}<g fill="#5f9c3c">{"".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x, y in ((268, 40), (290, 26), (120, 90), (388, 110), (84, 180), (366, 200), (320, 240)))}</g>{shine("M206 176 C216 150 226 134 238 122", 7, .6)}"""
save(__file__, ART)
