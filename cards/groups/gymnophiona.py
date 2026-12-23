"""Ringed caecilian winding out of the soil: no legs, hardly any eyes, a tentacle on each cheek."""
from _fish import *

BLUE = fur("#4a5f8a")
P = [(70, 340, 22), (92, 280, 24), (138, 236, 25), (194, 250, 26), (228, 290, 26), (276, 292, 26), (306, 240, 25), (304, 180, 24), (330, 134, 22), (368, 124, 13)]
soil = lambda y: f"M0 {y} C90 {y - 12} 180 {y - 4} 260 {y - 8} C330 {y - 12} 390 {y - 6} 448 {y - 4} V343 H0Z"
ART = f"""<path d="{soil(246)}" fill="#6b4c34"/><path d="M0 246 C90 234 180 242 260 238 C330 234 390 240 448 242 V256 C390 254 330 248 260 252 C180 256 90 248 0 260Z" fill="#8a6a48"/>{"".join(f'<path d="M{x} 244 q{b} {-h * .6:.0f} {b * 1.6:.0f} {-h} q{-b * .2:.1f} {h * .6:.0f} 8 {h}Z" fill="#6fa35c"/>' for x, h, b in ((24, 40, -7), (40, 56, 5), (404, 50, -6), (424, 36, 7)))}
<g fill="#543a26">{"".join(f'<ellipse cx="{(i * 83 + 20) % 448}" cy="{272 + (i * 37) % 56}" rx="9" ry="5"/>' for i in range(16))}</g>
<path d="{tube(*[(x, y, r + 6) for x, y, r in P[:7]])}" fill="#4a3220"/>{shaded("body", tube(*P), *BLUE, rings(P, 3, 0, "#dfe8f3", 2, 80) + line(" ".join(f"M{x + nx * r:.1f} {y + ny * r:.1f} L{x - nx * r:.1f} {y - ny * r:.1f}" for x, y, r, nx, ny in smooth(P)[3:78:3]), 3, "#dfe8f3"))}
{shaded("head", tube((332, 132, 23), (358, 124, 20), (384, 126, 12)), *BLUE)}{line("M394 132 C380 142 362 144 346 140", 3.2, "#26345a")}<circle cx="366" cy="118" r="3" fill="#1c2540"/>{line("M382 122 l8 -8", 4, "#dfe8f3")}{line("M414 150 q8 -10 14 0 t14 -2", 5, "#d98a80")}"""
save(__file__, ART)
