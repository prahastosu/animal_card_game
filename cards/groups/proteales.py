"""King protea, a crown of silver-pink bracts, and macadamias from the same southern family."""
from _plant import *

ring = lambda n, L, w, c, o: petals(0, 0, n, L, w, c, o, "point", edge=mix(c, "#5f1430", .35))
pro = ring(16, 146, 26, "#e88aa0", 0) + ring(16, 122, 24, "#f0a8b8", 11) + ring(14, 98, 22, "#f7c4ce", 4) + '<circle r="54" fill="#f7e6e6"/>' + "".join(f'<circle cx="{r * cos(i * 2.4):.0f}" cy="{r * sin(i * 2.4):.0f}" r="5.500" fill="{c}"/>' for i in range(64) for r, c in ((6.4 * i ** .5, ("#e8a0ae", "#fff6f3", "#d97a90")[i % 3]),))
mac = at(60, 274, 0, ball("m1", 0, 0, 30, fur("#7a4a2c")) + ball("m2", 58, 16, 24, fur("#7a4a2c")) + '<circle cx="58" cy="14" r="18" fill="#fff3dc"/><circle cx="58" cy="14" r="18" fill="none" stroke="#5f3a20" stroke-width="5"/>')
ART = f"""{close("#d9dfc9", "#ecf0e2")}{"".join(foliage(238 + 60 * sin(radians(a)), 160 - 60 * cos(radians(a)), a, 120, 48, c, "spoon", 4) for a, c in ((-130, "#4f8f58"), (130, "#4f8f58"), (-100, "#6fa06c"), (100, "#6fa06c"), (160, "#6fa06c"), (-160, "#6fa06c"), (-60, "#4f8f58"), (60, "#4f8f58")))}{at(238, 160, 0, pro, .96)}{mac}"""
save(__file__, ART)
