"""West African lungfish strolling along the swamp floor on fins like bootlaces."""
from _fish import *

TAWNY = fur("#8a7358")
P = [(28, 178, 3), (76, 196, 14), (140, 204, 27), (212, 198, 34), (280, 184, 34), (330, 180, 27), (358, 184, 15)]
blotch = "".join(dots(P, 5, 6, "#54432e", o, 6 + i * 2, 50, 1.5) for i, o in enumerate((.65, .2, -.2)))
ART = f"""{ripples((40, 50), (290, 56))}{bed("#8f7a50", "#665436")}{weed(28, 90)}{weed(420, 170)}{weed(400, 110, "#8fb85c")}
{edge("d", P, 0, 32, 20, far(TAWNY), rays=2)}{edge("a", P, 0, 18, 16, far(TAWNY), side=-1, rays=2)}{line("M296 206 C316 232 340 250 330 290 M176 222 C170 250 190 270 176 296", 8, "#5f4c36")}
{trunk("body", P, TAWNY, "#e6d8b4", blotch, low=.96, deep=.46)}{line("M270 206 C258 236 282 258 262 292 C258 298 268 300 276 296 M140 220 C124 246 142 270 122 294 C118 300 130 302 138 298", 9, "#a88c6c")}
{line("M302 156 C292 172 294 192 304 206", 3.2, "#54432e")}{line("M372 188 C356 200 336 202 318 196", 3.8, "#4a3a26")}{look(334, 168, 5.5, "#e8c86c", "#4a3a26")}<circle cx="360" cy="176" r="2.4" fill="#4a3a26"/>{at(404, 288, 0, '<path d="M-14 8 C-16 -8 0 -16 10 -8 C16 -2 12 8 4 8Z" fill="#a86a3c"/><path d="M-4 2 C-4 -6 6 -6 6 0" fill="none" stroke="#6b3f20" stroke-width="2.6"/><path d="M-20 8 H14" stroke="#d9b48c" stroke-width="5" stroke-linecap="round"/>', 1.3)}"""
save(__file__, ART)
