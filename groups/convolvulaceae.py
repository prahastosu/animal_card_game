"""Morning glory twisting up its pole, open at sunrise and finished by lunch."""
from _plant import *


def glory(x, y, s, r, c):
    return at(x, y, r, line("M0 0 C10 30 20 60 24 100", 13, "#f3e6f0") + f'<circle r="62" fill="{c}"/><circle r="62" fill="none" stroke="{mix(c, "#1a0a4a", .3)}" stroke-width="3"/>' + "".join(at(0, 0, a, '<path d="M0 0 L-9 -58 Q0 -64 9 -58Z" fill="#f7eefc" fill-opacity=".85"/>') for a in range(0, 360, 72)) + '<circle r="19" fill="#fff6d9"/><circle r="8" fill="#f7d95c"/>', s, s * .94)


bud = lambda x, y, r: at(x, y, r, '<path d="M-8 0 C-14 -30 -8 -60 0 -76 C8 -60 14 -30 8 0Z" fill="#a88ae8"/>' + line("M-6 -4 C4 -24 -6 -40 4 -62", 3.4, "#6f4fc0") + '<path d="M-10 4 C-12 -12 12 -12 10 4Z" fill="#6fae4c"/>')
vine = "".join(line(f"M198 {y} C190 {y - 14} 250 {y - 34} 250 {y - 46}", 7, "#7fbc54") for y in range(20, 370, 58))
vb = "".join(line(f"M250 {y - 46} C258 {y - 56} 200 {y - 54} 198 {y - 58}", 7, "#5f9c3c") for y in range(20, 370, 58))
ART = f"""{'<rect width="448" height="333" fill="#fbe3cf"/>'}<circle cx="80" cy="270" r="74" fill="#fdf0dc"/><circle cx="80" cy="270" r="46" fill="#f7cf7c"/>{vb}{line("M224 -10 V343", 17, "#a8805c")}{line("M219 -10 V343", 4, "#c9a47c")}{vine}{heart(196, 230, -100, .9, "#4f8f42")}{heart(252, 262, 104, .9, "#5f9c45")}{heart(252, 60, 96, .8, "#4f8f42")}{heart(196, 34, -120, .7, "#5f9c45")}{glory(118, 126, 1.1, 10, "#5f6fe0")}{glory(334, 170, 1.16, -14, "#8a5fd9")}{glory(210, 254, .74, 0, "#d96ab8")}{bud(364, 56, 30)}{bud(70, 60, -30)}{line("M362 60 C330 80 290 80 252 72 M72 62 C110 70 160 60 196 52", 5, "#7fbc54")}"""
save(__file__, ART)
