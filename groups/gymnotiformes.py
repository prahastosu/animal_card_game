"""Electric eel letting go six hundred volts: really a knifefish, swimming on one long belly fin."""
from _fish import *

BROWN = fur("#6b5a4a")
P = [(36, 116, 6), (84, 100, 16), (134, 130, 24), (166, 186, 29), (222, 220, 32), (286, 206, 34), (334, 176, 33), (360, 164, 24)]
zap = lambda x, y, r, s: at(x, y, r, '<path d="M0 0 L22 -10 L18 2 L42 -8 L36 4 L62 0 L30 16 L34 6 L10 16 L14 4Z" fill="#f7e04c"/>', s)
ART = f"""{deep("#23433f", "#4f7a70")}{bed("#4f5f4c", "#38473a")}{weed(30, 90, "#3f7a5c")}{weed(420, 110, "#3f7a5c")}
{zap(280, 118, -70, 1.2)}{zap(396, 116, -36, 1)}{zap(210, 156, -110, 1)}{zap(120, 220, 140, 1.1)}{zap(300, 258, 60, .8)}{zap(80, 72, -120, .9)}
{edge("a", P, 2, 56, lambda t: 17 + 4 * sin(t * 30), fur("#8a6a58"), side=-1, rays=3)}{trunk("body", P, BROWN, "#e8925c", dots(P, 6, 2.6, "#f0c86c", .3, 6, 60), low=.96, deep=.44)}
{fan("p", 316, 188, 130, 34, 30, fur("#8a6a58"), 4)}{line("M382 172 C366 184 350 188 334 186", 3.4, "#33281f")}{look(360, 154, 5, "#d9e0c0", "#33281f")}<circle cx="378" cy="156" r="2.4" fill="#33281f"/>
{at(404, 232, 158, shaded("f", "M30 0 C14 -14 -14 -14 -28 0 L-42 -11 C-38 -4 -38 4 -42 11 L-28 0 C-14 14 14 14 30 0Z", *fur("#a9c0c9")) + line("M16 -5 l8 8 M24 -5 l-8 8", 2.4, "#1c2b2b"), .9)}"""
save(__file__, ART)
