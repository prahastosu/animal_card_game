"""Naegleria in a warm pond: a creeping amoeba with grabbing suckers, and its two-whipped swimming form."""
from _germ import *

amoe = "M96 210 C70 190 70 150 104 140 C110 100 150 84 186 96 C214 70 262 78 276 108 C318 104 344 138 326 166 C348 196 318 226 286 218 C270 246 220 250 198 232 C166 250 116 244 96 210Z"
cup_ = lambda x, y: f'<circle cx="{x}" cy="{y}" r="17" fill="#e0905c" stroke="#8a3f3a" stroke-width="3"/><circle cx="{x}" cy="{y}" r="9" fill="#7a2c34"/>'
swim = lambda x, y, r, s: at(x, y, r, whip(8, -34, -76, 66, "#8a5a3c", 6, 28) + whip(-8, -34, -104, 66, "#8a5a3c", 6, 28) + skin("M0 -38 C22 -34 28 -6 20 18 C14 34 -14 34 -20 18 C-28 -6 -22 -34 0 -38Z", "#f0b07c", 4) + nucleus(0, -8, 9, "#8a3f8a"), s)
ART = f"""{water("#cfe9dc", "#b8dcc9")}{line("M30 343 C24 290 44 260 30 220 M420 343 C430 280 410 250 424 200 M398 343 C396 310 384 300 380 280", 9, "#8fc4a0")}{skin(amoe, "#f0a06c", 7, grains(210, 170, 90, 48, 34, 3, "#c9703f"))}{cup_(126, 180)}{cup_(196, 116)}{cup_(292, 144)}{nucleus(222, 172, 25, "#8a3f8a")}<circle cx="160" cy="206" r="14" fill="#fff" fill-opacity=".55"/><circle cx="276" cy="190" r="10" fill="#fff" fill-opacity=".55"/>{swim(376, 78, 30, .95)}{swim(70, 82, -24, .8)}{rod([(330, 268, 8), (354, 262, 8)], "#6f8fe0")}{rod([(120, 290, 8), (144, 296, 8)], "#6f8fe0")}{rod([(238, 296, 8), (258, 282, 8)], "#6f8fe0")}"""
save(__file__, ART)
