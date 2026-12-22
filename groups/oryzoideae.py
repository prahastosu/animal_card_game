"""Rice bowing with ripe grain over a flooded paddy."""
from _plant import *


def ear_(x, y, k, s, c="#e8c04c"):
    P = [(0, 0), (k * 14, -44), (k * 46, -58), (k * 78, -30), (k * 92, 22)]
    grains = sprig(P, lambda a, b, r, t: at(a, b, r, f'<ellipse cy="-9" rx="5" ry="11" fill="{c}"/><path d="M0 2 C5 -4 5 -14 0 -20Z" fill="{mix(c, "#7a4a10", .3)}"/>') if t > .3 else "", 2, 4, lean=32)
    return at(x, y, 0, stalk(P, 4, "#a8a03c") + grains, s)


blades = lambda x, c, h: "".join(foliage(x + d, 320, r, h, 15, c, "strap", 0, bend=b) for d, r, b in ((-6, -14, -40), (6, 13, 44), (0, -3, -10)))
mount = '<path d="M0 150 L70 96 L130 140 L210 84 L300 150 L370 110 L448 146 V200 H0Z" fill="#a9c9c0"/>'
ART = f"""<rect width="448" height="333" fill="#f3e8cf"/>{mount}<path d="M0 178 C150 168 300 172 448 180 V210 H0Z" fill="#b9cf6c"/><path d="M0 200 H448 V333 H0Z" fill="#8fc4cc"/>{line("M0 228 H448 M0 262 H448", 5, "#a9c45c")}{line("M40 246 h50 M300 244 h60 M180 284 h40 M390 290 h40", 4, "#cfe8ea")}
{blades(70, "#8fae4c", 170)}{blades(380, "#8fae4c", 170)}{line("M150 330 C146 260 150 200 156 150 M224 330 C224 250 222 180 222 120 M298 330 C302 260 298 200 292 154 M86 330 C84 270 86 230 88 200 M360 330 C362 270 362 230 362 200", 5, "#a8b04c")}{blades(150, "#7fae4c", 190)}{blades(300, "#7fae4c", 190)}{blades(224, "#6fa845", 210)}{ear_(156, 152, -1, 1.2)}{ear_(292, 156, 1, 1.2)}{ear_(222, 122, 1, 1.4)}{ear_(88, 202, -1, .8)}{ear_(362, 202, 1, .8)}"""
save(__file__, ART)
