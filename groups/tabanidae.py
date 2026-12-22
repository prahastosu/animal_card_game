"""Horsefly settled on a horse, with rainbow-striped eyes and jaws like scissors."""
from _bug import *

GR = fur("#6b645c")
P = [(0, -14, 26), (0, 30, 31), (0, 76, 23), (0, 104, 10)]
eye_ = "M2 -112 C20 -124 48 -112 48 -84 C46 -66 26 -58 4 -64Z"
half = legs([[(24, -48), (64, -74), (78, -112)], [(28, -30), (92, -20), (120, 6)], [(26, -8), (74, 62), (88, 104)]], 11, GR) + glass("M16 -40 C54 -28 100 40 104 96 C98 112 78 108 60 90 C34 62 18 20 10 -12Z", "M20 -34 C54 0 84 50 98 100 M16 -20 C38 24 60 66 80 100 M58 -10 L36 14 M84 36 L56 54", "#d9cfc0", "#5f564a", .8, 3) + shaded("eye", eye_, *fur("#3fae6c"), line("M-4 -100 C20 -112 40 -102 54 -92 M-4 -84 C20 -94 40 -86 54 -76", 7, "#c9408a")) + line("M8 -112 L22 -128 L30 -140", 7, "#3f3a34")
ART = f"""<rect width="448" height="333" fill="#9a6440"/>{line(" ".join(f"M{(i * 71) % 460 - 10} {(i * 43) % 340} q14 8 20 26" for i in range(46)), 4, "#84522f")}{line(" ".join(f"M{(i * 89 + 30) % 460 - 10} {(i * 67 + 20) % 340} q14 8 20 26" for i in range(18)), 4, "#b37c54")}
{at(222, 176, 32, f'''{shaded("body", tube(*P), *GR, line(" ".join(f"M-36 {y} q36 10 72 0" for y in range(4, 108, 17)), 5, "#3f3a34") + '<path d="M0 0 L8 12 H-8Z M0 18 L9 30 H-9Z M0 36 L9 48 H-9Z M0 54 L8 66 H-8Z M0 72 L7 83 H-7Z" fill="#d9cfb8"/>')}{flip(half)}{oval("chest", 0, -38, 32, 30, GR, line("M-14 -28 V24 M0 -30 V28 M14 -28 V24", 5, "#a89f90"))}<path d="M-5 -116 H5 L4 -64 H-4Z" fill="#d9cfb8"/>''', .98)}"""
save(__file__, ART)
