"""Sea lamprey turning its sucker toward you: rings of horny teeth, seven gill holes."""
from _fish import *

OLIVE = fur("#7f8a5c")
P = [(40, 122, 5), (84, 108, 17), (132, 132, 23), (150, 186, 25), (190, 234, 26), (248, 230, 28), (290, 180, 32), (310, 142, 32)]
teeth_ = "".join(at(0, 0, a, f'<path d="M{r} -4 L{r - 10} 0 L{r} 4Z" fill="#f0b84c"/>') for r, n in ((44, 18), (30, 12)) for a in range(0, 360, 360 // n))
blotch = dots(P, 5, 5, "#4f5a34", .35, 6, 62, 1.5) + dots(P, 5, 4, "#4f5a34", -.1, 8, 62, 1.5)
ART = f"""{ripples((30, 50), (190, 70))}{bed("#c9b48a", "#9f8658")}{rock("r", 60, 286, .7)}{rock("r2", 392, 284, .9)}
{edge("d1", P, 2, 20, 18, far(OLIVE), rays=3)}{edge("d2", P, 24, 38, 16, far(OLIVE), rays=3)}{edge("v", P, 0, 14, 14, far(OLIVE), side=-1, rays=3)}
{trunk("body", P, OLIVE, "#e6dfc0", blotch, low=.95, deep=.45)}<g fill="#3a4226">{"".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.6"/>' for x, y, *_ in smooth(P)[52:68:2][:7])}</g>
{at(322, 116, 0, '<circle r="62" fill="#5f6b40"/><circle r="56" fill="#d9a090"/><circle r="47" fill="#b8605c"/>' + teeth_ + '<circle r="16" fill="#3a1a1c"/><path d="M-9 -4 L0 6 L9 -4 L6 -10 H-6Z" fill="#f0b84c"/>')}{look(280, 172, 6, "#d9d4b0", "#3a4226")}"""
save(__file__, ART)
