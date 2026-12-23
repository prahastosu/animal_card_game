"""Silverfish caught eating an old book."""
from _bug import *

SIL = ("#ffffff", "#c3ccd6", "#84909e")
P = [(0, -88, 22), (0, -58, 34), (0, -20, 33), (0, 40, 23), (0, 96, 8)]
half = line("M10 -106 C34 -140 60 -140 78 -176 M4 98 C24 126 44 134 66 154", 4, "#84909e") + legs([[(26, -62), (54, -76), (62, -98)], [(30, -44), (62, -40), (80, -52)], [(28, -26), (56, -4), (72, 14)]], 8, ("", "#a9b4c0", "#84909e")) + line("M22 40 l10 8 M17 58 l10 9 M12 74 l9 9", 3, "#84909e")
text = line(" ".join(f"M{x} {y} h{w - (i * 23) % 40}" for i, y in enumerate(range(30, 320, 22)) for x, w in ((26, 170), (252, 170))), 5, "#cdbf9c")
ART = f"""<rect width="448" height="333" fill="#8a5a3c"/><path d="M8 8 H440 V325 H8Z" fill="#f5ecd3"/><path d="M212 8 C222 100 222 230 212 325 H236 C226 230 226 100 236 8Z" fill="#dccfa9"/>{text}<path d="M440 60 C412 58 400 78 412 92 C392 100 396 126 416 124 C410 142 424 154 440 150Z" fill="#8a5a3c"/>
{at(222, 172, 52, f'''{flip(half)}{line("M0 96 V170", 4, "#84909e")}{shaded("body", tube(*P), *SIL, line(" ".join(f"M-40 {y} q40 12 80 0" for y in range(-70, 100, 15)), 3.4, "#9aa6b3") + shine("M-16 -70 C-20 -30 -14 10 -8 40", 7, .7))}{oval("head", 0, -98, 17, 13, SIL)}{facet(-12, -102, 3.4, 4, "#17131c")}{facet(12, -102, 3.4, 4, "#17131c")}''', 1.04)}"""
save(__file__, ART)
