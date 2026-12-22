"""Capybara at the water's edge, calm as ever, with a small yellow bird riding on its back."""
from _mammal import *

FUR = fur("#b07a48")
BODY = [(76, 194, 34), (116, 178, 54), (180, 172, 60), (238, 168, 53), (276, 158, 41)]
HEAD = "M-36 -26 C-24 -46 10 -46 34 -36 C58 -30 80 -22 86 -8 C92 8 88 28 76 34 C54 40 28 36 6 36 C-22 38 -44 20 -44 0 C-44 -10 -42 -18 -36 -26Z"
BIRD = '<path d="M-20 -8 L-38 -2 L-20 -1Z" fill="#8a6a2c"/><path d="M-22 -8 C-18 -22 0 -26 10 -20 C12 -30 28 -30 30 -20 C30 -10 20 -2 6 0 C-8 2 -20 -2 -22 -8Z" fill="#f2c83c"/><path d="M-18 -10 C-8 -20 4 -18 8 -12 C0 -6 -10 -6 -18 -10Z" fill="#8a7430"/><path d="M29 -22 L40 -18 L29 -16Z" fill="#3a2c1c"/><circle cx="22" cy="-21" r="2.200" fill="#1c140c"/><path d="M0 0 V8 M7 0 V8" stroke="#3a2c1c" stroke-width="2.500"/>'
ART = f"""{ground(**MEADOW)}
{paw("hf", [(122, 206), (142, 244), (134, 287)], 21, far(FUR), claws="#4a3423")}{paw("af", [(262, 200), (278, 242), (278, 286)], 19, far(FUR), claws="#4a3423")}
{trunk("body", BODY, FUR, "#cf9c66", line("M120 132 l-10 14 M152 122 l-10 14 M186 120 l-10 14 M220 124 l-10 14 M136 154 l-10 12 M170 148 l-10 12 M206 148 l-10 12", 2.500, "#8a5a32"))}
{paw("h", [(96, 208), (120, 248), (102, 290)], 29, FUR, claws="#4a3423")}{paw("a", [(236, 204), (254, 248), (246, 290)], 25, FUR, claws="#4a3423")}
{at(172, 110, -2, BIRD, 1.05)}
{at(312, 140, 4, ear("e2", -4, -38, 4, 9, 15, far(FUR), "#5e4128") + shaded("head", HEAD, *FUR, '<path d="M54 -40 C64 -18 66 14 56 42 H100 V-40Z" fill="#8f6038"/>') + ear("e", -22, -30, -16, 10, 17, FUR, "#5e4128") + look(20, -24, 5.200, "#24160d", "#4a3423") + line("M12 -31 Q22 -36 32 -29", 3.500, "#8a5a32") + '<ellipse cx="78" cy="-14" rx="5" ry="3.500" fill="#2a1c14"/>' + line("M86 14 C74 18 62 18 48 13", 2.600, "#4a3020") + whiskers(68, 4, 22, "#e6c9a0"), 1.04)}"""
save(__file__, ART)
