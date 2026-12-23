"""Firefly writing its name in light over a summer meadow."""
from _bug import *

K = ("#7f6f6a", "#3f3330", "#241c1a")
P = [(140, 214, 14), (172, 202, 20), (214, 186, 22), (256, 170, 20)]
glow = lambda x, y, s: at(x, y, 0, '<circle r="30" fill="#e8f76c" fill-opacity=".14"/><circle r="16" fill="#e8f76c" fill-opacity=".3"/><circle r="6" fill="#f7ffb0"/>', s)
ART = f"""<rect width="448" height="333" fill="#1f2f54"/><g fill="#c9d3ec">{"".join(f'<circle cx="{(i * 97) % 448}" cy="{(i * 41 + 13) % 180}" r="{1.2 + i % 2 * .6}"/>' for i in range(16))}</g>{glow(60, 90, .8)}{glow(392, 212, .9)}{glow(40, 246, .6)}{glow(330, 268, .6)}{glow(404, 50, .5)}
<path d="M0 300 {"".join(f"l{9} {-30 - (i * 17) % 40} l{8} {30 + (i * 17) % 40} " for i in range(27))} V333 H0Z" fill="#16233f"/>
<circle cx="146" cy="222" r="88" fill="#e8f76c" fill-opacity=".12"/><circle cx="146" cy="222" r="56" fill="#e8f76c" fill-opacity=".25"/>
{glass("M250 156 C230 96 180 44 122 34 C104 48 116 84 146 112 C180 140 220 158 246 166Z", "M244 154 C212 104 170 66 126 50 M212 108 L190 126", "#c9d3e8", "#8f9cbc", .6)}{legs([[(262, 184), (278, 208), (266, 228)], [(240, 192), (246, 218), (230, 236)], [(222, 198), (214, 222), (196, 234)]], 7, K)}
{shaded("body", tube(*P), *K, rings(P, 5, 1, "#241c1a", 14, 30))}{shaded("lamp", tube((130, 222, 12), (150, 212, 17), (178, 202, 19)), "#ffffe0", "#eaf76c", "#c0d43c", line("M148 190 q8 18 4 40 M166 184 q8 18 4 38", 3, "#b0c43c"))}
{shaded("case", "M268 150 C252 112 214 82 172 76 C164 90 180 112 206 132 C228 150 252 162 266 164Z", *K, line("M262 150 C238 120 206 98 176 84", 4, "#e8a03c"))}{shaded("collar", "M250 148 C262 132 288 132 304 148 C308 166 296 184 274 188 C258 180 248 164 250 148Z", *fur("#e8705c"), '<ellipse cx="278" cy="156" rx="11" ry="9" fill="#3f3330"/>')}
{oval("head", 302, 170, 14, 14, K)}{facet(308, 168, 8, 9, "#0c0a0a")}{line("M310 158 C334 134 356 130 382 136 M306 156 C320 124 340 110 366 104", 4.500, "#a08c86")}"""
save(__file__, ART)
