"""Chinese giant salamander, 1.8 m of wrinkles, waiting under a rock in a mountain stream."""
from _fish import *

BROWN = fur("#7a6450")
P = [(28, 226, 9), (84, 238, 22), (150, 236, 34), (222, 230, 39), (286, 232, 36), (330, 238, 34)]
frill = lambda y0, n: "".join(f"q9 {9 if i % 2 else -9} 18 0 " for i in range(n))
ART = f"""{ripples((230, 40), (340, 80))}{bed("#b3a68c", "#867a62")}{shaded("roof", "M-10 -10 H190 C250 20 268 70 240 104 C200 136 90 126 -10 150Z", *fur("#8a8f94"), line("M40 60 l40 14 l-8 30 M140 30 l30 22", 4, "#656a70"))}{rock("r1", 416, 288, .8)}{rock("r2", 370, 300, .4)}
{edge("d", P, 0, 24, 24, far(BROWN), rays=0)}{edge("v", P, 0, 16, 16, far(BROWN), side=-1, rays=0)}{limb("af", [(300, 252), (336, 268), (346, 290)], 16, far(BROWN), 4, 14, 11, 22, None)}
{shaded("body", tube(*P), *BROWN, "".join(dots(P, 6, 8, "#54432f", o, 6 + i * 3, 50, 1.5) for i, o in enumerate((.6, .1))) + f'<path d="M110 256 {frill(0, 11)}" fill="none" stroke="#a08468" stroke-width="7" stroke-linecap="round"/>')}
{limb("l", [(136, 254), (116, 276), (134, 296)], 20, BROWN, 5, 14, 12, 20, None)}{limb("a", [(262, 256), (244, 276), (264, 296)], 20, BROWN, 4, 14, 12, 22, None)}
{shaded("head", "M296 202 C326 184 376 190 400 214 C414 230 412 248 396 260 C366 276 320 274 298 260 C282 242 282 216 296 202Z", *BROWN, "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#a08468"/>' for x, y in ((320, 208), (336, 204), (354, 206), (372, 212), (386, 222), (330, 222), (350, 220), (316, 262), (336, 266), (358, 266))))}{line("M408 236 C384 252 344 256 312 246", 4, "#3f3020")}{look(370, 222, 4, "#d9c08c", "#3f3020")}<circle cx="398" cy="224" r="2.4" fill="#3f3020"/>{fish("f", 398, 140, 196, .7, fur("#a9b9c0"))}"""
save(__file__, ART)
