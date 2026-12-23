"""Pine: a ripe cone opening its scales, winged seeds spinning away."""
from _plant import *

needles = lambda x, y, r, c, n=9, L=104: at(x, y, r, line(" ".join(f"M0 0 L{L * sin(radians(a)):.0f} {-L * cos(radians(a)):.0f}" for a in range(-n * 5, n * 5 + 1, 10)), 5, c))
row = lambda y, w, n: "".join(f'<g transform="translate({224 + (i - (n - 1) / 2) * w * 1.7 / n:.0f} {y})"><path d="M-24 -6 C-28 14 -14 26 0 27 C14 26 28 14 24 -6Z" fill="#a8703c"/><path d="M-24 0 C-27 16 -14 26 0 27 C14 26 27 16 24 0 C14 14 -14 14 -24 0Z" fill="#d9a66c"/><circle cy="18" r="3.500" fill="#6f4522"/></g>' for i in range(n))
cone = "".join(row(y, w, n) for y, w, n in ((268, 34, 2), (248, 58, 3), (226, 78, 4), (204, 90, 5), (182, 94, 5), (160, 86, 4), (138, 68, 3), (120, 44, 2)))
seed = lambda x, y, r: at(x, y, r, '<path d="M0 0 C-12 -14 -12 -38 2 -50 C14 -38 12 -14 0 0Z" fill="#e8d0a0"/><ellipse cy="3" rx="6" ry="8" fill="#6f4522"/>')
ART = f"""{close("#cfe3e6", "#e6f1f3")}{needles(110, 66, -150, "#3f7a4c")}{needles(110, 66, 160, "#4f8f58")}{needles(330, 74, 150, "#3f7a4c")}{needles(330, 74, -160, "#4f8f58")}{needles(224, 70, -100, "#3f7a4c")}{needles(224, 70, 100, "#3f7a4c")}{needles(60, 60, -40, "#4f8f58", 7, 80)}{needles(390, 60, 40, "#4f8f58", 7, 80)}{stalk([(-10, 50), (110, 66), (224, 64), (340, 76), (460, 56)], 17, "#7a5a40")}{line("M224 66 V120", 15, "#7a5a40")}
<ellipse cx="224" cy="200" rx="50" ry="84" fill="#5f3a1c"/>{cone}{seed(76, 246, 40)}{seed(366, 262, -50)}{seed(398, 206, 20)}{line("M94 270 q12 10 26 8 M344 240 q-10 -12 -8 -24", 4, "#ffffff")}"""
save(__file__, ART)
