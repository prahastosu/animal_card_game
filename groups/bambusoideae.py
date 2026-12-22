"""Moso bamboo: shoots that can climb a metre in a day, with a panda's idea of heaven overhead."""
from _plant import *


def cane(x, w, c, off, r=0):
    ys = list(range(-20 + off, 360, 74))
    return at(x, 0, r, f'<rect x="{-w}" y="-20" width="{w * 2}" height="380" fill="{c}"/><rect x="{w * .35:.1f}" y="-20" width="{w * .65:.1f}" height="380" fill="{mix(c, "#10261a", .22)}"/><rect x="{-w * .7:.1f}" y="-20" width="{w * .28:.1f}" height="380" fill="{mix(c, "#ffffff", .35)}"/>' + "".join(f'<rect x="{-w - 3}" y="{y}" width="{w * 2 + 6}" height="7" rx="3" fill="{mix(c, "#ffffff", .4)}"/><rect x="{-w - 2}" y="{y + 7}" width="{w * 2 + 4}" height="4" fill="{mix(c, "#10261a", .4)}"/>' for y in ys))


spray = lambda x, y, k, c: line(f"M{x} {y} q{k * 30} -10 {k * 58} 6", 4, c) + "".join(foliage(x + k * a, y + b, k * r, L, 15, c, "lance", 0) for a, b, r, L in ((24, -4, 60, 54), (40, -2, 100, 62), (58, 6, 76, 60), (56, 6, 130, 56), (30, -4, 142, 50)))
shoot = lambda n, x, h, w: shaded(n, f"M{x - w} 322 C{x - w * 1.1:.0f} {322 - h * .5:.0f} {x - w * .5:.0f} {322 - h * .85:.0f} {x} {322 - h} C{x + w * .5:.0f} {322 - h * .85:.0f} {x + w * 1.1:.0f} {322 - h * .5:.0f} {x + w} 322Z", *fur("#a8804c"), line(" ".join(f"M{x - w * 1.2:.0f} {322 - y} Q{x + (w if i % 2 else -w) * .3:.0f} {322 - y - 34} {x + w * 1.2:.0f} {322 - y - 4}" for i, y in enumerate(range(6, int(h), 24))), 4, "#7a5630")) + foliage(x, 326 - h, -14, 22, 8, "#7fae4c", "lance", 0) + foliage(x, 326 - h, 16, 20, 8, "#7fae4c", "lance", 0)
ART = f"""<rect width="448" height="333" fill="#d3e8cc"/>{cane(30, 9, "#a9cfa0", 20)}{cane(176, 8, "#a9cfa0", 40)}{cane(262, 9, "#a9cfa0", 8)}{cane(420, 9, "#a9cfa0", 50)}{cane(96, 21, "#6fae4c", 34, 1)}{cane(338, 23, "#7fb84c", 0, -1)}{cane(214, 15, "#5f9c45", 56)}{spray(118, 66, 1, "#4f8f42")}{spray(314, 128, -1, "#5f9c45")}{spray(362, 84, 1, "#4f8f42")}{spray(74, 160, -1, "#5f9c45")}<path d="M-10 306 C100 288 330 292 458 308 V343 H-10Z" fill="#8a7a4c"/>{shoot("s1", 270, 128, 25)}{shoot("s2", 156, 86, 20)}{shoot("s3", 396, 60, 16)}"""
save(__file__, ART)
