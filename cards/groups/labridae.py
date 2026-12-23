"""Parrotfish biting off coral with its beak; what comes out the other end is beach sand."""
from _fish import *

TEAL = fur("#2fa8a0")
PINK = "#f07a9c"
P = [(76, 142, 15), (128, 148, 34), (196, 156, 52), (260, 166, 53), (308, 178, 34)]
sc = "".join(line(f"M{x} {y} q12 11 0 22", 3, PINK) for k, y in enumerate((114, 134, 154, 174, 194)) for x in range(112 + k % 2 * 13, 254, 26))
ART = f"""{ripples((40, 40), (300, 50))}{bed()}{caudal("t", 84, 142, 6, 62, 52, 52, .7, fur("#f0b83c"), 5)}{edge("d", P, 5, 38, 24, fur(PINK), rays=3)}{edge("a", P, 6, 22, 22, fur(PINK), side=-1, rays=3)}
{shaded("body", tube(*P), *TEAL, sc)}{fan("p", 236, 178, 146, 56, 42, fur("#f0b83c"), 5)}{fan("v", 250, 214, 122, 32, 24, fur(PINK), 3)}
{shaded("head", "M266 116 C300 118 334 146 346 178 C350 196 338 212 318 216 C296 222 272 216 258 206 C246 176 250 140 266 116Z", *fur("#4fc0a8"), f'<path d="M262 162 C290 156 320 164 346 176 M262 182 C286 184 306 192 320 204" fill="none" stroke="{PINK}" stroke-width="6"/>')}
<path d="M336 172 C350 172 360 182 358 194 L342 194 L332 190Z M334 196 L354 200 C350 210 342 214 330 214Z" fill="#f3f1e2" stroke="#9aa89a" stroke-width="2"/>{look(300, 146, 9, "#f7d04c", "#1c5a56")}
{coral(400, 304, 1.9, "#e8705c")}{coral(352, 306, 1.1, "#f0a04c")}<g fill="#e8705c"><circle cx="366" cy="176" r="4"/><circle cx="374" cy="160" r="3"/><circle cx="380" cy="184" r="3"/></g><g fill="#d9c48c">{"".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x, y in ((110, 196), (98, 214), (112, 226), (90, 240), (104, 254), (84, 270), (118, 244), (100, 282)))}</g>"""
save(__file__, ART)
