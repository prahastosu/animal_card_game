"""Star anise: eight-pointed pods, each boat holding one polished seed."""
from _plant import *

BR = fur("#96562c")
pod = lambda n: f'<path d="M0 0 C-22 -18 -26 -52 0 -88 C26 -52 22 -18 0 0Z" fill="{BR[2]}"/><path d="M-3 -6 C-19 -24 -21 -52 -3 -80Z M3 -6 C19 -24 21 -52 3 -80Z" fill="{BR[0]}"/><path d="M0 -10 C-9 -26 -9 -50 0 -72 C9 -50 9 -26 0 -10Z" fill="#5f2f14"/>'
star = lambda n, x, y, s, r: at(x, y, r, "".join(at(0, 0, i * 45, pod(i) + ball(f"{n}{i}", 0, -36, 9, fur("#d9843c"), 14) * (i != 3)) for i in range(8)) + f'<circle r="9" fill="{BR[0]}"/>', s)
flower = at(382, 70, 20, petals(0, 0, 12, 46, 9, "#f7dce0", 0, "point") + petals(0, 0, 9, 30, 8, "#e88aa0", 12, "point") + '<circle r="9" fill="#a8bf5c"/>')
ART = f"""{close("#f3dcc0", "#faecd9")}{foliage(330, 120, 100, 120, 46, "#4f8f42", "spoon", 5)}{foliage(350, 100, 168, 116, 44, "#5f9c45", "spoon", 5)}{foliage(372, 60, -76, 96, 36, "#3f7a3c", "spoon", 5)}{flower}{star("a", 184, 180, 1.42, 8)}{star("b", 370, 264, .66, 24)}{star("c", 56, 62, .56, 0)}{ball("s1", 300, 306, 9, fur("#d9843c"), 13, 60)}{ball("s2", 40, 292, 9, fur("#d9843c"), 13, -40)}"""
save(__file__, ART)
