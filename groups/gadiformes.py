"""Atlantic cod over the cold shelf: three back fins, one chin whisker, a pale line down its side."""
from _fish import *

OCHRE = fur("#a08a58")
P = [(74, 164, 9), (122, 166, 21), (188, 168, 38), (256, 170, 46), (314, 172, 38), (356, 178, 22)]
fleck = "".join(dots(P, 4, 4, "#6b5a34", o, 6 + i % 2 * 2, 42, 1.3) for i, o in enumerate((.8, .5, .2)))
ART = f"""{ripples((40, 50), (300, 46))}{bed("#c9c0a0", "#9a9070")}{rock("r", 56, 290, .8)}{weed(420, 90)}
{caudal("t", 80, 164, 0, 50, 42, 42, .85, far(OCHRE), 5)}{edge("d1", P, 29, 41, 34, far(OCHRE), rays=3)}{edge("d2", P, 17, 28, 28, far(OCHRE), rays=3)}{edge("d3", P, 8, 16, 22, far(OCHRE), rays=3)}{edge("a1", P, 15, 26, 24, far(OCHRE), side=-1, rays=3)}{edge("a2", P, 7, 14, 18, far(OCHRE), side=-1, rays=3)}
{trunk("body", P, OCHRE, "#f3eeda", fleck + '<path d="M70 164 C140 160 190 160 226 146 C256 134 290 136 306 144" fill="none" stroke="#f3eeda" stroke-width="4"/>', low=.95, deep=.52)}
{fan("p", 276, 186, 158, 54, 36, OCHRE, 5)}{fan("v", 292, 212, 122, 38, 18, OCHRE, 3)}{line("M306 134 C290 158 292 188 308 208", 3.2, "#5f5030")}{line("M378 184 C362 194 344 196 328 192", 3.6, "#5f5030")}{line("M342 204 q2 12 -4 22", 4.5, "#c9b484")}{look(338, 160, 9, "#e8d48c", "#4a3f24")}"""
save(__file__, ART)
