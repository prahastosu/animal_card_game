"""Cone snail firing a poisoned harpoon into a goby: a hunter at snail speed with a bullet's reflexes."""
from _soft import *

SH = ("#fff8e8", "#f3dfb8", "#b8905c")
net = "".join(f'<path d="M{x} {y} l10 -14 l10 14 l-10 12Z" fill="{c}"/>' for j, y in enumerate(range(130, 270, 22)) for i, x in enumerate(range(50 + j % 2 * 12, 270, 24)) for c in (("#8a4a24", "#c9803c", "#5f2f18")[(i + j) % 3],))
ART = f"""{water("#8fd0de", "#7cc0cf")}{ripples((40, 44), (300, 40))}{coral(420, 306, 1.1, "#e88ab0")}{bed()}
{shaded("foot", "M56 262 C76 220 230 236 276 258 C292 270 292 292 280 300 C210 310 90 308 50 298 C38 290 44 272 56 262Z", *fur("#d9c09a"), spots([(110, 288, 5), (150, 292, 5), (190, 288, 5), (232, 290, 5), (260, 282, 4)], "#8a6a48"))}
{shaded("shell", "M44 192 C40 176 56 150 78 142 L70 128 L92 138 C140 128 226 178 276 244 C280 256 272 264 258 262 C190 272 90 262 56 226 C46 214 42 204 44 192Z", *SH, net + line("M90 138 C70 160 58 196 66 232", 7, "#8a4a24"))}
{line("M268 246 C286 236 296 222 294 206", 17, "#e8d3ae")}{line("M284 232 l12 4 M290 218 l12 2", 5, "#8a6a48")}{line("M276 262 C300 258 308 250 326 226", 13, "#e8785c")}{line("M326 226 L352 186", 4, "#fff")}<path d="M352 186 l-9 4 l3 -10Z" fill="#fff"/>{line("M262 268 l24 8", 5, "#d9c09a")}<circle cx="288" cy="277" r="3.400" fill="#17110d"/>
{at(366, 156, -36, shaded("fish", tube((-54, 0, 5), (-20, 2, 14), (24, 0, 19), (48, 2, 13)), *fur("#6fa3d9"), line("M-30 -20 q8 20 0 40 M-8 -24 q8 22 0 46 M14 -24 q8 22 0 46", 6, "#3f6fa8")) + '<path d="M-50 0 L-82 -18 L-74 0 L-82 18Z" fill="#3f6fa8"/><path d="M-20 -14 L4 -38 L22 -18Z" fill="#3f6fa8"/>' + '<circle cx="40" cy="-7" r="7" fill="#fff"/><circle cx="41" cy="-7" r="4" fill="#17131c"/>' + line("M58 6 q-6 4 -10 2", 3, "#26486e"))}{line("M316 176 l-12 -10 M328 160 l-6 -14", 4, "#ffffff")}"""
save(__file__, ART)
