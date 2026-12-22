"""Dunkleosteus closing in: car-sized armoured fish with blades of bone for teeth."""
from _fish import *

P = [(40, 180, 8), (88, 172, 26), (148, 160, 54), (210, 154, 72)]
FOOD = "M-26 0 C-12 -12 12 -12 24 0 L36 -10 C32 -4 32 4 36 10 L24 0 C12 12 -12 12 -26 0Z"
ART = f"""{sea(22)}<g transform="translate(34 14) scale(.9)">{caudal("t", 48, 180, 8, 46, 66, 36, .5, STONE_FAR)}{blade("d", 128, 112, -14, 46, 34, 22, STONE_FAR)}
{trunk("body", P, STONE, CREAM, low=.9, deep=.45)}{fan("pf", 196, 214, 118, 62, 44, STONE_FAR)}{fan("pv", 104, 194, 132, 30, 24, STONE_FAR, 3)}
{shaded("jaw", "M214 200 C250 206 292 214 332 224 L342 200 C350 212 350 236 336 248 C300 262 236 256 204 232Z", "#968b75", "#857b67", "#665d4b")}
<path d="M232 176 L352 164 L334 226 C296 220 260 212 226 206Z" fill="#4a4030"/><path d="M316 224 L334 180 L346 200 L342 226Z" fill="#e8e1d1"/>
{shaded("skull", "M196 84 C240 60 310 72 346 108 C362 126 368 146 364 162 L356 192 L338 166 C318 168 296 172 274 184 C262 206 236 226 206 230 C184 186 180 126 196 84Z", *HORN, line("M206 92 C232 118 262 122 288 112 M262 122 C262 146 258 166 262 188 M196 150 C218 156 240 158 260 156 M318 92 C312 108 314 124 322 136", 3.4, "#8c826c"))}
<path d="M360 150 L356 194 L336 166Z" fill="#e8e1d1"/>{eye(308, 128, 9)}</g>
{at(412, 168, 180, shaded("prey", FOOD, "#d9d4ca", "#b7ad9b", "#8c826c") + '<circle cx="-16" cy="-2" r="2.4" fill="#2f2a1e"/>', 1.1)}{bubbles(396, 92)}"""
save(__file__, ART)
