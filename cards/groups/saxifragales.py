"""Houseleeks and stonecrops, rosettes that store their own water, tucked into a dry stone wall."""
from _plant import *


def rose(x, y, s, c, tip, n=11):
    out = ""
    for j, (L, w) in enumerate(((78, 21), (66, 20), (53, 18), (40, 15), (27, 11))):
        cc = mix(c, "#ffffff", j * .09)
        out += "".join(at(0, 0, i * 360 / n + j * 17, f'<path d="M0 0 C{-w} {-L * .4:.0f} {-w} {-L * .8:.0f} 0 {-L} C{w} {-L * .8:.0f} {w} {-L * .4:.0f} 0 0Z" fill="{cc}" stroke="{mix(cc, "#10261a", .3)}" stroke-width="2.200"/><path d="M{-w * .42:.0f} {-L * .84:.0f} Q0 {-L * .9:.0f} 0 {-L} Q0 {-L * .9:.0f} {w * .42:.0f} {-L * .84:.0f} Q0 {-L * .7:.0f} {-w * .42:.0f} {-L * .84:.0f}Z" fill="{tip}"/>') for i in range(n))
    return at(x, y, 0, out, s)


sed_ = lambda x, y, h: line(f"M{x} {y} V{y - h}", 6, "#a8b85c") + "".join(foliage(x, y - i * 11, k * 60, 17, 9, "#a8bf5c", "round", 0) for i in range(1, int(h / 11)) for k in (1, -1)) + "".join(at(x + a, y - h + b, a, petals(0, 0, 5, 13, 4, "#f7d03c", 0, "point") + '<circle r="3" fill="#d9942c"/>', 1) for a, b in ((-20, 4), (0, -8), (20, 4), (-9, 12), (11, 12)))
st = lambda n, x, y, w, h, c: shaded(n, f"M{x + 9} {y} H{x + w - 9} Q{x + w} {y} {x + w} {y + 9} V{y + h - 9} Q{x + w} {y + h} {x + w - 9} {y + h} H{x + 9} Q{x} {y + h} {x} {y + h - 9} V{y + 9} Q{x} {y} {x + 9} {y}Z", *fur(c))
ART = f"""<rect width="448" height="333" fill="#d9e9f0"/>{sed_(66, 220, 120)}{sed_(110, 222, 90)}{sed_(386, 220, 126)}{sed_(346, 222, 84)}{sed_(420, 222, 80)}<rect y="222" width="448" height="111" fill="#6f6a64"/>{st("s1", -10, 214, 130, 58, "#a8a298")}{st("s2", 124, 224, 150, 50, "#96908a")}{st("s3", 278, 216, 180, 56, "#aaa59c")}{st("s4", -30, 276, 180, 70, "#96908a")}{st("s5", 154, 278, 130, 68, "#aaa59c")}{st("s6", 288, 276, 180, 70, "#9c968c")}{rose(224, 176, 1.28, "#7fae7c", "#c9405c")}{rose(110, 246, .66, "#8fb88c", "#c9405c", 9)}{rose(342, 254, .74, "#a88ab0", "#7a3f7a", 10)}{rose(270, 290, .42, "#8fb88c", "#c9405c", 9)}"""
save(__file__, ART)
