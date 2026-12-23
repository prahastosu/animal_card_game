"""Mononykus digging into a termite mound: stubby arms ending in one thick claw, long legs, fine feathers."""
from _card import STONE, ground, save, shaded
from _theropod import INK, arm, at, body, claw, eye, feathers, fuzz, leg, line

BODY = [(56, 78, 3), (92, 98, 5), (134, 122, 10), (176, 142, 22), (220, 160, 25), (252, 156, 15), (270, 130, 8), (282, 104, 7), (296, 88, 7)]
HEAD = "M-10 -10 C2 -23 22 -22 34 -13 C48 -8 64 -1 74 5 C76 9 72 12 66 11 C46 11 28 13 12 15 C-6 15 -14 2 -10 -10Z"
MOUND = "M300 304 C310 262 318 232 332 206 C338 188 352 168 364 176 C378 150 396 172 398 196 C412 220 424 262 436 304Z"
dirt = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((300, 238, 4), (290, 252, 3), (304, 262, 5), (280, 268, 3), (292, 284, 4), (274, 286, 3)))
bugs = "".join(at(x, y, a, '<ellipse rx="4.500" ry="2.600"/><circle cx="5" r="2.400"/>') for x, y, a in ((352, 214, -60), (366, 240, -100), (344, 250, -40), (388, 226, 200), (374, 272, -80), (396, 262, 230)))
ART = f"""{ground(tufts=((22, 30, -7), (36, 42, 4), (50, 26, 9)))}
{shaded("mound", MOUND, "#cbc3b4", "#b5ac9b", "#968d7b", '<path d="M318 214 C328 206 342 212 342 226 C342 240 326 246 314 240Z" fill="#4a4336"/>')}<g fill="#4a4336">{bugs}</g><g fill="#968d7b">{dirt}</g>
{leg("far", (212, 172), (236, 204), (214, 238), (238, 288), 17, far=True)}
{feathers(62, 82, 180, 238, 7, 34, 7)}
{body("body", BODY, outline=fuzz(BODY, 4))}
{leg("near", (186, 164), (210, 206), (174, 236), (184, 288), 21)}
{at(296, 82, 14, shaded("head", HEAD, *STONE, line("M-8 -4 C10 -12 28 -8 44 0", 6, "#776c57")) + line("M70 9 C54 9 40 11 26 12", 2.2) + eye(20, -7, 6) + '<ellipse cx="62" cy="3" rx="2" ry="1.300" fill="#2f2a1e"/>', .92)}
{claw(296, 206, 10, 26, 6, INK)}
{shaded("stub", "M252 160 C268 158 280 176 286 190 L304 200 C304 212 296 216 288 212 L268 204 C250 198 238 168 252 160Z", *STONE)}{claw(293, 207, 14, 34, 7.5, INK)}"""
save(__file__, ART)
