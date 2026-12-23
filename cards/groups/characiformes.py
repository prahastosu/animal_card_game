"""Red-bellied piranha: blunt bulldog jaw full of interlocking triangles."""
from _fish import *

STEEL = fur("#6b7f8a")
BODY = "M96 168 C118 116 184 74 252 78 C306 82 344 116 356 152 C362 166 358 178 352 186 C340 226 290 262 230 256 C170 250 120 218 96 176Z"
ART = f"""{ripples((36, 60), (310, 40))}{bed("#b89f6c", "#8a7448")}{weed(32, 150)}{weed(420, 130)}
{caudal("t", 104, 172, 0, 70, 66, 66, .55, far(STEEL), 5)}{fan("d", 216, 92, 232, 62, 58, far(STEEL), 5)}{fan("ad", 142, 116, 214, 22, 18, far(STEEL), 0)}{at(158, 238, 0, shaded("a", "M56 14 C30 22 0 40 -20 54 C-26 30 -24 4 -14 -16Z", *fur("#e0503c"), line("M40 10 L-8 44 M24 6 L-14 30", 2.4, "#9c3426")))}
{shaded("body", BODY, *STEEL, '<path d="M130 210 C180 200 230 210 272 196 C300 186 316 196 356 190 V270 H110Z" fill="#e0503c"/>' + "".join(f'<circle cx="{x + k % 2 * 9}" cy="{y}" r="2.6" fill="#b9d0d9"/>' for k, y in enumerate(range(112, 194, 13)) for x in range(130, 262, 18)))}
<path d="M364 170 C344 172 324 180 312 194 C322 208 344 210 358 200Z" fill="#4a1c20"/>{"".join(f'<path d="M{x - 5} {y} L{x + 5} {y - 1.5} L{x + 1} {y + 13}Z" fill="#fff"/>' for x, y in ((324, 183), (334, 179), (344, 176), (354, 173)))}{"".join(f'<path d="M{x - 5} {y} L{x + 5} {y} L{x} {y - 12}Z" fill="#fff"/>' for x, y in ((320, 202), (330, 206), (340, 207), (350, 205)))}
{shaded("chin", "M308 194 C322 208 344 212 362 198 C364 214 350 230 332 230 C316 226 304 212 308 194Z", *fur("#d9584a"))}
{line("M280 122 C266 148 268 178 286 204", 3.6, "#3f4f58")}{fan("p", 270, 196, 140, 46, 36, fur("#e8705c"), 4)}{look(318, 144, 12, "#e8402c", "#2f3a42")}{line("M300 124 L336 132", 5, "#4a5a64")}"""
save(__file__, ART)
