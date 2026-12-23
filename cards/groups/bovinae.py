"""American bison head down on the prairie: shoulder hump, shaggy dark front half, beard."""
from _mammal import *

FUR = fur("#9a6a40")
DARKER = ("#7a5a44", "#4a3022", "#2e1d14")
HORNS = ("#8a8078", "#4a4440", "#2a2624")
BODY = [(84, 170, 32), (128, 166, 46), (180, 152, 60), (206, 138, 69), (232, 131, 74), (258, 142, 64), (278, 160, 50)]
shag = lambda pts, h: "".join(f'<path d="M{x - 9} {y} L{x - 1} {y + h + (i % 3) * 6} L{x + 9} {y}Z" fill="{DARKER[1]}"/>' for i, (x, y) in enumerate(pts))
ART = f"""{ground(**SAVANNA)}
{tailed("tail", [(60, 154, 6), (42, 182, 4), (40, 210, 3)], FUR)}<path d="M40 202 C30 216 32 230 38 240 C48 230 50 216 43 202Z" fill="#2e1d14"/>
{hoof("hf", [(114, 188), (136, 226), (120, 256), (126, 286)], 22, far(FUR), size=1.200)}{hoof("af", [(268, 190), (290, 232), (286, 258), (288, 286)], 20, far(DARKER), size=1.200)}
{shag([(196 + i * 12, 206 - i, ) for i in range(8)], 20)}
{shaded("body", tube(*BODY), *FUR, f'<path d="M206 40 C186 90 214 130 190 176 L200 250 H350 V40Z" fill="{DARKER[1]}"/><path d="M206 200 C240 200 290 190 320 170 V250 H190Z" fill="{DARKER[2]}"/>' + line("M226 90 l-6 20 M250 82 l-4 20 M218 130 l-6 20 M246 124 l-4 22 M272 104 l-2 20 M234 162 l-4 18", 3.400, DARKER[0]))}
{hoof("h", [(94, 182), (122, 228), (100, 258), (106, 288)], 35, FUR, size=1.100)}{shag([(226, 214), (238, 218), (250, 218), (262, 212)], 26)}{hoof("a", [(246, 186), (258, 234), (252, 260), (254, 288)], 30, DARKER, size=1.100)}
{at(320, 186, 34, curved("h2", [(-4, -34, 8), (14, -48, 7), (20, -66, 2)], far(HORNS)) + '<path d="M-10 26 L-2 66 L10 40 L18 72 L30 36Z" fill="#2e1d14"/>' + shaded("head", "M-50 -10 C-50 -42 -14 -54 12 -44 C36 -34 58 -18 72 -4 C82 8 78 24 64 28 C40 34 16 44 -10 42 C-38 38 -50 18 -50 -10Z", *DARKER, '<path d="M30 -40 C34 -16 32 6 24 40 H90 V-40Z" fill="#5f4030"/><path d="M62 -20 C58 0 60 16 66 34 H92 V-20Z" fill="#2a1c16"/>' + line("M-30 -20 l-4 18 M-14 -30 l-4 18 M-34 8 l-2 16 M-16 0 l-2 18 M4 -34 l-2 16", 3.400, DARKER[0])) + ear("e", -24, -8, -80, 7, 20, DARKER, None, .4) + curved("h1", [(-14, -24, 10), (-18, -46, 9), (-6, -64, 6), (4, -72, 1.500)], HORNS) + look(30, -12, 4.600, "#3a2014", "#2a1810") + '<ellipse cx="73" cy="4" rx="3.500" ry="5" fill="#0f0a08" transform="rotate(-20 73 4)"/>' + line("M70 24 C60 24 54 22 46 18", 2.400, "#1f1410"), 1.02)}"""
save(__file__, ART)
