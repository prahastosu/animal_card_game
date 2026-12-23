"""Phytophthora, the water mould behind the Irish famine, rotting a potato and sending out lemon-shaped spore sacs."""
from _germ import *

lemon = lambda x, y, r, s=1: at(x, y, r, '<path d="M0 20 C-20 10 -22 -16 -5 -26 Q0 -36 5 -26 C22 -16 20 10 0 20Z" fill="#eef0dc" stroke="#7f8a5c" stroke-width="4"/>' + spots([(-6, -8, 3), (6, -6, 3), (0, 6, 3)], "#a8b47c"), s)
zoo = lambda x, y, r: at(x, y, r, whip(8, 0, 10, 40, "#7f8a5c", 4, 20, 2.6) + whip(-6, 0, 190, 26, "#7f8a5c", 3, 14, 2.6) + '<ellipse rx="10" ry="7" fill="#d3dcae" stroke="#7f8a5c" stroke-width="2.500"/>')
blight = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5a4a24"/><circle cx="{x}" cy="{y}" r="{r * .55:.0f}" fill="#3a2f1a"/>'
ART = f"""{close("#e0e3d6", "#eff1e8")}{foliage(100, 150, -52, 130, 76, "#5f8f42", "egg", 5)}{foliage(108, 146, 16, 142, 80, "#6f9c45", "egg", 5)}{blight(56, 96, 15)}{blight(132, 74, 17)}{blight(112, 108, 9)}{line("M104 148 C110 180 130 200 150 216", 8, "#7a8a4c")}
{line("M262 196 C250 150 262 120 250 84 M256 140 C232 126 220 116 208 104 M300 190 C304 140 320 110 330 70 M310 130 C334 120 344 110 356 98 M340 204 C366 176 380 160 396 150 M220 216 C200 190 190 180 180 170", 5, "#a8b47c")}{lemon(250, 78, -4)}{lemon(202, 98, -40, .9)}{lemon(332, 62, 10, 1.05)}{lemon(364, 92, 44, .9)}{lemon(404, 142, 52, .9)}{lemon(174, 162, -40, .7)}
{shaded("spud", "M144 262 C140 210 210 176 282 184 C356 180 414 212 408 262 C402 308 330 320 270 314 C200 320 148 306 144 262Z", *fur("#c99a5c"), '<path d="M230 176 C300 170 360 186 372 214 C360 246 330 232 306 250 C280 264 262 236 236 238 C212 232 212 190 230 176Z" fill="#5f4430"/><path d="M252 190 C300 186 340 196 348 212 C330 226 300 220 282 228 C258 222 240 206 252 190Z" fill="#fbfaf0"/>' + line("M176 260 q8 -6 16 0 M340 284 q8 -6 16 0 M232 288 q8 -6 16 0", 4, "#8a6238"))}{zoo(70, 226, -10)}{zoo(92, 272, 20)}{zoo(44, 300, -20)}"""
save(__file__, ART)
