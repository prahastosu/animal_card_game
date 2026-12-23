"""Hagfish tying itself in a knot to scrape off its own slime."""
from _fish import *

PINKY = fur("#c98f8a")
ALL = [(52, 224, 7), (104, 238, 15), (170, 226, 20), (232, 176, 21), (226, 114, 20), (168, 100, 20), (136, 146, 20), (176, 196, 21), (250, 214, 21), (318, 188, 20), (362, 160, 16)]
goo = "".join(line(d, 5, "#f7fbf2") for d in ("M84 258 C86 276 82 286 86 300", "M150 252 C156 272 150 284 152 306", "M256 242 C250 262 258 276 254 300", "M300 220 C306 246 300 262 304 290"))
ART = f"""{deep("#2c4058", "#6f8aa8")}{bed("#8f9a94", "#66716e")}{edge("d", ALL, 0, 14, 12, far(PINKY), rays=0)}{edge("v", ALL, 0, 14, 10, far(PINKY), side=-1, rays=0)}
{shaded("a", tube(*ALL[:5]), *PINKY)}{shaded("b", tube(*ALL[3:]), *PINKY, dots(ALL[3:], 4, 2.6, "#f3dcd6", -.62, 14, 60))}{shaded("c", tube(*ALL[1:4]), *PINKY)}
<g fill-opacity=".8">{goo}</g><g fill="#f7fbf2" fill-opacity=".8"><circle cx="86" cy="304" r="6"/><circle cx="152" cy="309" r="7"/><circle cx="254" cy="303" r="6"/><circle cx="304" cy="293" r="5"/></g>
{line("M372 150 q14 -10 22 -8 M376 158 q14 -2 24 2 M374 168 q12 6 20 14 M366 174 q8 8 10 18", 4.5, "#a86a64")}<ellipse cx="372" cy="165" rx="5" ry="7" fill="#5a2c30"/><circle cx="348" cy="150" r="3" fill="#8a5a58"/>"""
save(__file__, ART)
