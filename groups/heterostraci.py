"""Pteraspis: jawless swimmer in a bony shell, with a beak, a back spike and a tail that leans down."""
from _fish import *

P = [(76, 188, 7), (124, 176, 20), (180, 168, 34), (230, 168, 38)]
ART = f"""{sea(30)}{bubbles(396, 106)}{ground(tufts=())}{weed(40, 70, "#a39982")}{weed(410, 60, "#a39982")}
<g transform="translate(-6 0) rotate(-6 224 170)">{caudal("t", 82, 188, -12, 62, 34, 66, .62, STONE_FAR)}
{trunk("body", P, STONE, CREAM, line(" ".join(f"M{x + (k % 2) * 8} {y} q-9 7 0 14" for k, y in enumerate((150, 164, 178, 192)) for x in range(116, 200, 17)), 2.4, MARK))}
{at(226, 136, 0, f'<path d="M16 8 C2 -22 -22 -44 -48 -52 C-42 -30 -34 -8 -26 8Z" fill="{MARK}"/>')}
{shaded("plate", "M196 128 C236 114 290 128 322 152 L396 164 C400 167 400 171 396 173 L326 186 C296 210 240 222 200 208 C188 184 186 152 196 128Z", *HORN, line("M206 178 C250 172 296 172 330 172 M262 130 C254 146 254 160 258 174 M210 136 C240 140 250 150 256 164", 3, "#8c826c"))}
<path d="M250 206 C236 222 214 232 188 236 C196 222 204 212 212 206Z" fill="{MARK}"/>{line("M322 188 q-14 2 -22 10", 3)}{eye(300, 162, 6, False)}</g>"""
save(__file__, ART)
