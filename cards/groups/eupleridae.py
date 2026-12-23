"""Fossa leaping between trees in Madagascar: cat-like, long tail, half-pulled-in claws."""
from _mammal import *

FUR = fur("#a5673c")
BODY = [(128, 180, 23), (164, 160, 31), (212, 142, 33), (262, 124, 31), (298, 108, 22)]
TAIL = [(132, 174, 11), (96, 198, 10), (58, 206, 9), (22, 192, 5)]
DUSK = "#3a2418"
trees = shaded("t1", "M-10 -10 H34 C28 100 32 220 44 350 H-10Z", "#a5814f", "#86643c", "#5f4526", line("M12 40 v60 M20 150 v50", 3, "#5f4526")) + shaded("b1", "M340 232 C380 236 420 226 460 214 V242 C420 254 380 262 336 256Z", "#a5814f", "#86643c", "#5f4526", line("M364 246 q40 0 70 -14", 3, "#5f4526"))
ART = f"""{trees}{leaf(30, 96, -20, 1.3)}{leaf(32, 118, 30, 1.1)}{leaf(400, 226, -80, 1.2)}{leaf(424, 220, -40, 1)}{leaf(392, 250, 80, 1.1)}
{tailed("tail", TAIL, FUR)}
{paw("hf", [(150, 176), (126, 210), (92, 232), (64, 256)], 17, far(FUR), claws=DUSK, rot=134)}{paw("af", [(290, 128), (336, 132), (374, 112)], 14, far(FUR), claws=DUSK, rot=-34)}
{trunk("body", BODY, FUR, "#e6c39a")}
{paw("h", [(142, 178), (134, 224), (108, 256), (86, 286)], 26, FUR, claws=DUSK, rot=124)}{paw("a", [(272, 130), (320, 166), (364, 156)], 20, FUR, claws=DUSK, rot=-22)}
{at(324, 82, -6, ear("e2", 2, -28, 14, 11, 17, far(FUR), "#d99a80") + shaded("head", "M-30 -12 C-26 -34 -2 -40 16 -30 C30 -24 44 -14 50 -4 C54 8 46 18 34 18 C14 26 -12 26 -24 14 C-32 6 -34 -4 -30 -12Z", *FUR, '<path d="M12 6 C26 -2 42 -2 56 4 V30 H2Z" fill="#e6c39a"/>') + ear("e", -14, -24, -16, 13, 19, FUR, "#e6b098") + look(18, -12, 5.600, "#c98a2c", DUSK) + nose(49, -5, 6, DUSK) + line("M46 7 C38 12 30 12 22 9", 2.200, DUSK) + whiskers(36, 3, 26, "#fff6e8"), 1.08)}"""
save(__file__, ART)
