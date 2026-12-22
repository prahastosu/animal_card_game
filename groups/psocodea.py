"""Head louse holding on: every foot is a hook made to fit one human hair."""
from _bug import *

TAN = fur("#c9a87c", .4)
P = [(0, 4, 26), (0, 44, 42), (0, 90, 34), (0, 116, 18)]
hook = lambda x, y, r: at(x, y, r, line("M0 0 C14 -4 22 4 16 16", 6, "#7a5a34"))
half = line("M12 -84 C24 -96 34 -98 42 -110", 7, TAN[2]) + legs([[(22, -44), (58, -66), (78, -92)], [(28, -28), (76, -30), (104, -48)], [(26, -10), (76, 12), (104, 14)]], 15, TAN) + hook(78, -92, -40) + hook(104, -48, -10) + hook(104, 14, 10)
hair = lambda d, w=11: line(d, w, "#5f3f28") + line(d, w * .3, "#8a6244")
ART = f"""<rect width="448" height="333" fill="#f3d6bc"/>{hair("M20 343 C40 220 10 100 60 -10")}{hair("M90 343 C120 230 90 110 150 -10")}{hair("M400 343 C370 230 410 110 370 -10")}{hair("M448 260 C420 180 440 80 430 -10")}{at(384, 210, 10, oval("nit", 0, 0, 11, 18, ("#ffffff", "#f3e8d0", "#c9b48c")))}
{at(222, 160, 12, f'''{flip(half)}{shaded("body", tube(*P), *TAN, '<path d="M-10 30 C-16 60 -10 90 0 104 C12 90 16 60 10 30Z" fill="#a83a34"/>' + line(" ".join(f"M-46 {y} q14 6 22 2 M46 {y} q-14 6 -22 2" for y in range(24, 118, 16)), 5, "#8a6640"))}{shaded("chest", "M-28 -52 C-20 -60 20 -60 28 -52 C36 -30 32 -6 26 4 H-26 C-32 -6 -36 -30 -28 -52Z", *TAN)}{oval("head", 0, -74, 19, 24, TAN)}{facet(-16, -76, 4.500, 5, "#2b1a14")}{facet(16, -76, 4.500, 5, "#2b1a14")}''', 1.12)}{hair("M296 343 C312 220 284 110 330 -10")}"""
save(__file__, ART)
