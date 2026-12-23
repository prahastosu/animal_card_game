"""Sea wasp, a see-through box with 24 eyes and the worst sting in the sea."""
from _soft import *

ICE = ("#ffffff", "#bfe0f3", "#86b8d9")
trail = lambda x, d: "".join(line(f"M{x + k * 5} 214 C{x + k * 9 + d} 246 {x + k * 12 - d} 280 {x + k * 14 + d} 338", 4, "#d9ecf7") for k in (-2, -1, 0, 1, 2))
foot_ = lambda n, x, r, t=ICE: at(x, 176, r, shaded(n, "M-13 0 C-16 18 -12 34 0 44 C12 34 16 18 13 0Z", *t))
ART = f"""{water("#4f94b8", "#4486aa")}{trail(158, -10)}{trail(290, 10)}{trail(196, 6)}{trail(256, -6)}{foot_("p3", 194, 6, far(ICE))}{foot_("p4", 254, -6, far(ICE))}
<g opacity=".88">{shaded("bell", "M138 180 C132 130 130 90 150 58 C176 26 272 26 298 58 C318 90 316 130 310 180 C280 194 168 194 138 180Z", *ICE)}</g><path d="M178 48 C170 90 172 140 182 188 M270 48 C278 90 276 140 266 188" fill="none" stroke="#86b8d9" stroke-width="5"/><ellipse cx="224" cy="184" rx="70" ry="10" fill="#6fa8cc"/>
<g opacity=".6">{at(224, 70, 0, "".join(at(0, 0, a, '<path d="M0 0 C14 10 14 34 0 44 C-14 34 -14 10 0 0Z" fill="#f3fbff"/>') for a in (-66, -22, 22, 66)))}</g>{"".join(f'<circle cx="{x}" cy="158" r="7" fill="#f7f3e6"/><circle cx="{x}" cy="159" r="4" fill="#241a20"/>' for x in (164, 284))}{shine("M156 122 C152 98 154 80 166 66", 9, .8)}{foot_("p1", 152, 16)}{foot_("p2", 296, -16)}{fish("f", 70, 100, 188, .9, fur("#f7c93c"))}{fish("f2", 386, 90, -8, .7, fur("#f7c93c"))}"""
save(__file__, ART)
