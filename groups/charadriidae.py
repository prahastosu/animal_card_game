"""Northern lapwing guarding its eggs: long wispy crest, green gloss, broad black breast band."""
from _feather import *

GREEN = ("#5f9a80", "#2f6b58", "#1e463c")
BODY = [(108, 210, 12), (148, 196, 32), (202, 186, 42), (246, 166, 34), (266, 136, 24)]
egg = lambda n, x, y, r: at(x, y, r, shaded(n, "M-15 0 C-14 -12 6 -13 16 -4 C20 2 14 11 0 12 C-10 12 -16 8 -15 0Z", *fur("#c9b98a"), spots([(-6, -3, 3), (2, 3, 2.500), (6, -4, 2.500), (-3, 6, 2)], "#4a3a28")))
ART = f"""{ground(**MEADOW)}<path d="M292 300 C300 284 400 284 410 300 C392 308 312 308 292 300Z" fill="#6b4a2c"/>{egg("e1", 330, 292, 8)}{egg("e2", 356, 289, -10)}{egg("e3", 380, 293, 14)}
{shank("lf", (206, 218), (224, 254), (218, 290), 13, far(SNOW), "#a34a3c", 1.100)}
{feathers(118, 206, 168, 192, 5, 64, 16, ("#2f2d33", "#f7f4ee"))}
{shaded("body", tube(*BODY), *SNOW, '<path d="M226 226 C214 180 230 140 246 112 H310 V190 C286 214 254 230 226 226Z" fill="#26262c"/><path d="M96 180 C130 178 150 190 160 206 L120 232 H90Z" fill="#c9803a"/>')}
{shank("l", (184, 222), (200, 258), (188, 292), 15, SNOW, "#b8584a", 1.100)}
{folded("w", 236, 180, -4, 140, 62, GREEN, INKS, 5, 2, '<path d="M-30 -22 C-50 -34 -76 -26 -90 -12 C-70 -18 -50 -14 -34 -8Z" fill="#8a5fa8" fill-opacity=".65"/>')}
{at(278, 114, 2, line("M-14 -22 C-34 -34 -44 -50 -66 -56 M-10 -24 C-26 -40 -38 -58 -56 -68", 4.500, "#26262c") + bill("b", 22, 4, 4, 22, 9, INKS) + shaded("head", "M-26 4 C-28 -20 -6 -30 10 -24 C26 -18 30 -2 22 10 C12 22 -22 24 -26 4Z", *SNOW, '<path d="M-20 -40 H40 V-4 C28 -8 22 -6 18 -12 C4 -16 -10 -14 -22 -6Z M30 6 C16 6 8 12 2 20 L10 34 H40Z" fill="#26262c"/><path d="M-6 0 C2 4 10 4 18 2" stroke="#8a8078" stroke-width="3" fill="none"/>') + look(8, -7, 5.500, "#3a2414", "#26262c"))}"""
save(__file__, ART)
