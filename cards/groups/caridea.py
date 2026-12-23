"""Pistol shrimp snapping its oversized claw: the bubble it fires is louder than a gunshot."""
from _bug import *

OLV = fur("#6fa35c")
P = [(84, 236, 12), (92, 194, 20), (132, 162, 27), (186, 160, 31), (238, 176, 27), (264, 188, 14)]
burst = "".join(f'<path d="M0 0" /><path d="M{34 * cos(radians(a)):.0f} {34 * sin(radians(a)):.0f} L{(58 if i % 2 else 46) * cos(radians(a)):.0f} {(58 if i % 2 else 46) * sin(radians(a)):.0f}" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>' for i, a in enumerate(range(0, 360, 30))).replace('<path d="M0 0" />', "")
ART = f"""{ripples((40, 50), (170, 60))}{bed()}{rock("r", 50, 296, .8)}{coral(24, 280, .9, "#e88a7a")}
{line("M264 182 C300 130 330 90 320 40 M266 186 C306 160 316 130 350 116", 3.6, "#e8785c")}{legs([[(226, 192), (244, 238), (236, 290)], [(204, 192), (204, 242), (192, 290)], [(182, 190), (164, 238), (152, 292)]], 8, fur("#e8a05c"))}{"".join(at(x, y, a, '<path d="M-7 0 C-14 14 -10 28 0 34 C10 26 12 14 7 0Z" fill="#f0b08c"/>') for x, y, a in ((168, 188, 14), (146, 186, 26), (126, 194, 40)))}
{legs([[(244, 200), (272, 230), (300, 218)]], 10, far(OLV))}{fan("t", 86, 240, 110, 46, 48, fur("#e8a03c"), 4)}{shaded("body", tube(*P), *OLV, rings(P, 6, 1, "#3f6b34", 6, 34) + dots(P, 6, 3, "#f0d06c", .3, 9, 46))}
{shaded("shell", "M176 130 C212 126 248 148 276 180 C262 206 226 206 180 194 C168 172 168 150 176 130Z", *OLV, line("M190 150 q20 8 26 30", 4, "#3f6b34"))}{facet(254, 170, 7, 7, "#17131c")}
{legs([[(248, 196), (272, 214), (292, 198)]], 16, OLV)}{shaded("low", "M288 194 C300 212 340 210 364 188 C356 184 344 186 330 184Z", *fur("#e8785c"))}{shaded("claw", "M284 204 C268 176 282 146 316 142 C344 138 368 152 378 172 C360 172 346 178 334 188 C322 204 300 216 284 204Z", *fur("#e8785c"), spots([(300, 164, 5), (316, 158, 4), (306, 184, 4), (330, 164, 4)], "#b84a34"))}
{at(402, 196, 0, '<circle r="30" fill="#ffffff" fill-opacity=".6" stroke="#ffffff" stroke-width="4"/><circle cx="-9" cy="-10" r="7" fill="#fff"/>' + burst, .74)}"""
save(__file__, ART)
