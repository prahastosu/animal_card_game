"""Animals and scenery drawn for the game: those without a card, and those whose card hides or folds part of the body.
Same canvas (448 x 333) and tools as the cards. DRAWN holds the animals, SCENERY the decorations."""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cards/groups"))
from _mammal import *  # noqa: E402,F403
from _plant import feather_leaf, foliage, stalk  # noqa: E402

INK = "#24170f"


def cat(coat, pale, tail="", marks="", leg_marks=("", "", "", ""), before="", over="", face="", inner="#e9b9a6", iris="#e8a92c", s=1.06, tail_joints=((74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6))):
    """A big cat walking: body, four legs, long tail, broad head. `before` goes behind the head, `over` on top of it."""
    body = [(92, 158, 34), (140, 156, 46), (200, 158, 47), (262, 150, 50), (312, 138, 42)]
    return (tailed("tail", tail_joints, coat, tail)
            + paw("hf", [(124, 176), (152, 224), (146, 256), (166, 290)], 21, far(coat), leg_marks[0]) + paw("af", [(300, 168), (326, 222), (344, 290)], 21, far(coat), leg_marks[1])
            + trunk("body", body, coat, pale, marks)
            + paw("h", [(104, 168), (128, 222), (104, 256), (114, 292)], 32, coat, leg_marks[2]) + paw("a", [(272, 164), (280, 222), (284, 292)], 30, coat, leg_marks[3])
            + before
            + at(350, 104, 0, ear("e2", 6, -34, 8, 13, 22, far(coat), inner)
                 + shaded("head", "M-46 -4 C-48 -36 -18 -52 10 -46 C30 -42 42 -30 48 -16 C60 -12 72 -2 72 10 C72 24 58 34 42 34 C28 46 4 48 -16 40 C-36 34 -46 16 -46 -4Z", *coat,
                          f'<path d="M20 4 C30 -10 60 -10 78 2 V32 L30 52 L-10 50 C10 42 18 22 20 4Z" fill="{pale}"/>' + face)
                 + ear("e", -20, -36, -14, 14, 24, coat, inner) + look(26, -14, 5.6, iris, INK)
                 + '<path d="M56 -8 C66 -10 76 -2 74 6 C66 10 58 4 54 -2Z" fill="#8a4a44"/>' + line("M68 9 C66 20 52 26 38 22", 2.6, INK)
                 + f'<g fill="{INK}"><circle cx="46" cy="8" r="1.6"/><circle cx="52" cy="12" r="1.6"/><circle cx="43" cy="14" r="1.6"/></g>' + line("M46 8 Q30 6 14 14 M50 13 Q34 18 20 28", 1.4, "#fff") + over, s))


def rosettes(points, step, rows, r, ink, core):
    """Leopard spots: broken dark rings with a darker middle."""
    out = ""
    for i, (x, y, w, nx, ny) in enumerate(smooth(points)[2::step]):
        for off in rows[i % 2]:
            a, b = x + nx * w * off, y + ny * w * off
            out += (f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r * .7:.1f}" fill="{core}"/><circle cx="{a:.1f}" cy="{b:.1f}" r="{r}" fill="none" stroke="{ink}" stroke-width="{r * .62:.1f}" '
                    f'stroke-dasharray="{r * 1.5:.1f} {r * .6:.1f}" transform="rotate({i * 50 + off * 90:.0f} {a:.1f} {b:.1f})"/>')
    return out


def patches(points, step, rows, k, start=1, fill="#b0662c"):
    return "".join(at(round(x + nx * w * o, 1), round(y + ny * w * o, 1), int(i * 47 + o * 60) % 360, f'<path d="M-9 -7 L2 -10 L10 -3 L8 7 L-3 10 L-11 3Z" fill="{fill}" stroke="{fill}" stroke-width="2" stroke-linejoin="round"/>', round(k * (w + 12) / 58, 2))
                   for i, (x, y, w, nx, ny) in enumerate(smooth(points)[start::step]) for o in rows[i % 2])


def mane(x, y, rx, ry, n, colour, h=26):
    """Shaggy ring of hair around (x, y)."""
    lock = lambda a, r, c: at(round(x + rx * r * cos(a), 1), round(y + ry * r * sin(a), 1), a * 180 / pi + 90 + 14, f'<path d="M-13 8 C-14 -8 -6 {-h * .8:.0f} 4 {-h} C8 {-h * .6:.0f} 14 -6 13 8Z" fill="{c}"/>')  # noqa: E731
    return ("".join(lock(2 * pi * i / n, 1, colour[2]) for i in range(n)) + f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{colour[2]}"/>'
            + "".join(lock(2 * pi * (i + .5) / n, .8, colour[1]) for i in range(n)) + f'<ellipse cx="{x}" cy="{y}" rx="{rx * .8}" ry="{ry * .8}" fill="{colour[1]}"/>')


def lion(male):
    coat, hair = fur("#d9a354"), fur("#8a4f24")
    tuft = f'<path d="M0 222 H34 V250 H0Z" fill="{"#5a3018" if male else "#4a2c18"}"/>'
    return cat(coat, "#f6e6c8", tuft, before=mane(338, 112, 62, 66, 17, hair) if male else "", face=line("M-24 14 q-6 10 -4 20", 2.4, coat[2]),
               over="".join(at(x, y, r, f'<path d="M-9 8 C-9 -6 -2 -18 4 -22 C6 -12 10 -2 9 8Z" fill="{hair[i % 2]}"/>') for i, (x, y, r) in enumerate([(-34, -28, -40), (6, -44, 12), (-8, -46, -2)])) if male else "")


def leopard():
    coat, body = fur("#e8b45c"), [(92, 158, 34), (140, 156, 46), (200, 158, 47), (262, 150, 50), (312, 138, 42)]
    dot = lambda pts, r=4: spots([(x, y, r) for x, y in pts], INK)  # noqa: E731
    near = dot([(100, 176), (114, 190), (98, 200), (126, 206), (112, 218), (124, 232), (106, 244), (112, 260), (108, 276)]), dot([(262, 170), (280, 180), (264, 194), (284, 204), (268, 216), (284, 228), (276, 242), (286, 258), (280, 274)])
    return cat(coat, "#fbf0dc", rings([(74, 146, 9), (42, 176, 7), (30, 216, 6), (14, 238, 6)], 5, 2, INK, 4),
               rosettes(body, 4, ((.72, .1, -.42), (.42, -.2)), 7.5, INK, "#b9782c"), (dot([(136, 206), (150, 230), (148, 250), (158, 270)], 3.4), dot([(318, 206), (330, 228), (336, 250), (342, 270)], 3.4), *near),
               face=dot([(-30, -14), (-14, -26), (0, -34), (-24, 6), (-8, -8), (12, -34), (-34, -2), (-12, 14), (4, 22)], 3.4))


def giraffe():
    """Standing tall; the canvas is taller than a card's, so it starts above the top."""
    coat = fur("#f0d29a")
    body, neck = [(92, 150, 30), (130, 138, 42), (180, 130, 47), (224, 122, 42)], [(214, 120, 38), (252, 62, 24), (280, -6, 18), (300, -72, 14)]
    leg = lambda n, j, w, t: hoof(n, j, w, t, patches([(*p, w * (1 - .5 * i / 3)) for i, p in enumerate(j)][:3], 4, ((.4, -.6), (-.1,)), 1, 2), "#5a4030")  # noqa: E731
    horns = "".join(line(f"M{x} -16 L{x - 4} -36", 5, "#c99a5a") + f'<circle cx="{x - 4}" cy="-38" r="5" fill="#3a261a"/>' for x in (2, -10))
    return (tailed("tail", [(66, 146, 6), (50, 184, 4), (50, 220, 3)], coat) + '<path d="M50 212 C40 230 40 246 46 260 C56 250 60 230 53 214Z" fill="#3a261a"/>'
            + leg("hf", [(116, 162), (132, 224), (122, 280), (128, 330)], 20, far(coat)) + leg("af", [(222, 150), (236, 220), (232, 276), (236, 330)], 19, far(coat))
            + shaded("body", tube(*body), *coat, patches(body, 5, ((.66, 0, -.62), (.34, -.34)), 1))
            + line("M" + " L".join(f"{x + 1:.0f} {y - 3:.0f}" for x, y, a in back(neck, 7, None, 2)), 7, "#8a4a20") + shaded("neck", tube(*neck), *coat, patches(neck, 5, ((.5, -.5), (0,)), 1, 5))
            + leg("h", [(98, 158), (116, 224), (98, 280), (104, 334)], 30, coat) + leg("a", [(204, 146), (208, 220), (204, 278), (206, 334)], 26, coat)
            + at(306, -78, 12, horns + shaded("head", "M-26 -6 C-24 -24 -2 -26 12 -18 C28 -12 46 -8 56 0 C64 8 60 18 48 18 C30 20 12 20 -4 20 C-22 20 -30 6 -26 -6Z", *coat, '<path d="M36 -16 C34 0 36 10 40 26 H76 V-16Z" fill="#d9b88a"/>' + spots([(-14, 0, 5), (-4, 12, 4), (20, 8, 4)], "#b0662c"))
                 + ear("e", -20, -10, -60, 6, 22, coat, "#e8b59c", .7) + look(8, -7, 4.8, "#2a1810", "#5a3a22") + '<ellipse cx="54" cy="4" rx="3" ry="2" fill="#4a3022"/>' + line("M56 13 C48 15 42 14 34 11", 2, "#7a5230"), 1.05))


def hippo():
    hide = fur("#8f7f8a")
    body = [(76, 176, 44), (130, 168, 62), (200, 166, 68), (262, 166, 62), (306, 158, 50)]
    return (tailed("tail", [(40, 160, 8), (24, 184, 5), (24, 200, 6)], hide)
            + pillar("hf", [(128, 206), (140, 244), (140, 284)], 38, far(hide), "#5a4e56") + pillar("af", [(290, 206), (300, 244), (302, 284)], 36, far(hide), "#5a4e56")
            + trunk("body", body, hide, "#c9a3a4", line("M146 112 C136 140 140 176 152 204 M286 108 q14 30 6 66", 3, hide[2]))
            + pillar("h", [(98, 200), (100, 246), (96, 287)], 46, hide, "#5a4e56") + pillar("a", [(258, 202), (256, 246), (252, 287)], 42, hide, "#5a4e56")
            + at(336, 146, 12, ear("e2", 0, -40, 10, 8, 14, far(hide), "#c98f94") + shaded("head", "M-46 -4 C-48 -36 -18 -50 8 -42 C28 -38 40 -26 56 -26 C82 -28 98 -8 96 18 C94 44 66 54 40 48 C16 50 -14 48 -32 36 C-44 26 -46 12 -46 -4Z", *hide, '<path d="M0 60 C10 34 50 26 104 30 V70 H0Z" fill="#c9a3a4"/>')
                 + ear("e", -20, -38, -14, 9, 16, hide, "#c98f94") + f'<ellipse cx="14" cy="-36" rx="13" ry="10" fill="{hide[1]}"/>' + look(16, -36, 5.4, "#4a2e1e", "#5a4a52")
                 + '<ellipse cx="78" cy="-16" rx="6" ry="4" fill="#4e424a" transform="rotate(24 78 -16)"/>' + line("M92 26 C74 34 48 34 26 24", 3, "#5a4a52") + spots([(60, 8, 2), (70, 14, 2), (60, 18, 2), (82, 8, 2)], "#5a4a52"), 1.08))


def camel(coat="#d0a264", wool="#a87a40", humps=1):
    coat = fur(coat)
    hump = lambda n, x, k: at(x, 0, 0, shaded(n, f"M{170 - 62 * k:.0f} 128 C{170 - 52 * k:.0f} 66 {170 - 20 * k:.0f} 46 170 48 C{170 + 24 * k:.0f} 50 {170 + 46 * k:.0f} 86 {170 + 62 * k:.0f} 130 L170 160Z", *coat, f'<path d="M{170 - 44 * k:.0f} 90 C{170 - 36 * k:.0f} 56 {170 - 14 * k:.0f} 40 172 44 C{170 + 18 * k:.0f} 46 {170 + 34 * k:.0f} 70 {170 + 42 * k:.0f} 92 C190 80 150 78 {170 - 44 * k:.0f} 90Z" fill="{wool}"/>'))  # noqa: E731
    body, neck = [(82, 158, 32), (130, 150, 44), (190, 148, 46), (244, 154, 40)], [(236, 156, 34), (286, 168, 24), (318, 132, 18), (326, 84, 15), (332, 56, 14)]
    return (tailed("tail", [(56, 150, 6), (42, 182, 4), (42, 212, 5)], coat, '<path d="M30 196 H56 V224 H30Z" fill="#7a5230"/>')
            + paw("hf", [(112, 172), (128, 224), (118, 262), (122, 290)], 19, far(coat)) + paw("af", [(238, 172), (250, 230), (250, 290)], 18, far(coat))
            + (hump("hump", 0, 1) if humps == 1 else hump("hump2", -52, .62) + hump("hump", 44, .62))
            + trunk("body", body, coat, "#e3c48e") + shaded("neck", tube(*neck), *coat, stripe(neck, -.8, 12, wool))
            + paw("h", [(94, 168), (112, 222), (96, 262), (100, 292)], 30, coat) + paw("a", [(222, 170), (224, 230), (222, 292)], 25, coat, '<ellipse cx="226" cy="232" rx="12" ry="8" fill="' + wool + '"/>')
            + at(340, 42, 4, ear("e2", -18, -20, 0, 6, 13, far(coat), "#8a5f30") + shaded("head", "M-32 -8 C-28 -28 -8 -32 8 -24 C24 -18 44 -20 58 -14 C70 -8 70 6 64 14 C56 22 44 22 32 18 C14 22 -6 26 -20 20 C-34 14 -36 2 -32 -8Z", *coat, '<path d="M42 -24 C38 -8 42 8 48 26 H80 V-24Z" fill="#e3c48e"/>')
                 + ear("e", -26, -16, -24, 7, 14, coat, "#8a5f30") + look(8, -9, 5, "#3a2414", "#8a5f30") + line("M0 -13 C6 -17 12 -17 19 -11 M16 -13 l5 -4 M18 -10 l6 -2", 2.2, "#4a2e18") + line("M56 -6 q6 0 7 5", 2.6, "#5a3a20") + line("M64 9 C54 12 44 11 36 6", 2.4, "#5a3a20"), 1.06))


def buffalo():
    hide, horn = fur("#4f4844"), ("#a89c8c", "#7d7264", "#544a40")
    body = [(80, 168, 38), (130, 160, 54), (196, 154, 60), (256, 148, 58), (300, 144, 44)]
    return (tailed("tail", [(48, 154, 6), (32, 190, 4), (32, 226, 3)], hide) + '<path d="M32 218 C24 232 24 246 30 256 C40 246 42 232 35 219Z" fill="#241c18"/>'
            + hoof("hf", [(122, 186), (140, 226), (128, 258), (134, 286)], 25, far(hide), size=1.25) + hoof("af", [(284, 178), (300, 228), (296, 258), (298, 286)], 24, far(hide), size=1.25)
            + trunk("body", body, hide, None, line("M140 116 C132 140 134 170 144 196 M262 100 q14 40 2 76", 3, hide[2]))
            + hoof("h", [(94, 180), (116, 226), (98, 258), (104, 288)], 38, hide, size=1.15) + hoof("a", [(258, 178), (262, 230), (256, 260), (258, 288)], 34, hide, size=1.15)
            + at(342, 134, 20, at(-16, -18, 96, ear("e2", 0, 0, 0, 9, 34, far(hide), "#7a6a60", .3)) + shaded("head", "M-46 -8 C-46 -34 -16 -46 8 -38 C28 -30 48 -18 66 -8 C82 0 86 22 74 32 C60 40 38 34 22 34 C2 40 -24 38 -36 24 C-44 14 -46 4 -46 -8Z", *hide, '<path d="M58 -16 C50 2 54 22 62 40 H94 V-16Z" fill="#2a2320"/>')
                 + at(-26, -8, -110, ear("e", 0, 0, 0, 10, 36, hide, "#8a7468", .3)) + curved("horn", [(0, -34, 15), (-26, -36, 13), (-44, -14, 9), (-38, -52, 6), (-22, -72, 2)], horn, "#5f5448")
                 + curved("horn2", [(6, -34, 14), (26, -42, 11), (44, -34, 8), (48, -60, 5), (38, -78, 2)], horn, "#5f5448") + look(20, -10, 5, "#3a2014", "#1e1814") + '<ellipse cx="76" cy="8" rx="4" ry="5.500" fill="#0f0a08"/>' + line("M78 28 C66 28 58 26 50 20", 2.4, "#15100d"), 1.04))


def fennec():
    coat = fur("#ecc88e")
    body = [(108, 196, 22), (150, 190, 32), (204, 188, 33), (256, 180, 32), (286, 168, 24)]
    dark = lambda x: f'<path d="M{x - 30} 270 H{x + 40} V300 H{x - 30}Z" fill="#c99a62"/>'  # noqa: E731
    return (tailed("tail", [(100, 190, 9), (62, 206, 19), (36, 236, 20), (20, 262, 7)], coat, '<path d="M0 246 H50 V290 H0Z" fill="#3a2a1e"/>')
            + paw("hf", [(136, 206), (154, 240), (144, 266), (156, 290)], 14, far(coat)) + paw("af", [(268, 196), (284, 240), (292, 290)], 14, far(coat))
            + trunk("body", body, coat, "#fdf4e2")
            + paw("h", [(120, 202), (138, 238), (120, 266), (128, 292)], 21, coat, dark(124)) + paw("a", [(250, 194), (254, 240), (254, 292)], 19, coat, dark(254))
            + at(314, 136, 6, ear("e2", 8, -26, 20, 17, 66, far(coat), "#e8aa9c", .7) + shaded("head", "M-38 -4 C-38 -30 -12 -40 10 -32 C26 -26 34 -14 44 -4 C56 2 70 8 72 14 C70 22 54 22 42 20 C28 32 4 34 -14 28 C-30 24 -38 10 -38 -4Z", *coat, '<path d="M14 6 C28 0 48 2 76 8 V36 H-20 C0 32 10 20 14 6Z" fill="#fdf4e2"/>')
                 + ear("e", -18, -24, -20, 19, 72, coat, "#f0b8a8", .7) + look(24, -7, 6.4, "#3a2014", INK) + nose(70, 12, 5, "#17100c") + line("M64 19 C54 23 46 22 40 18", 2, "#6a4a34") + whiskers(56, 14, 18, back=True), 1.02))


DRAWN = {"lion": lion(True), "lioness": lion(False), "leopard": leopard(), "giraffe": giraffe(), "hippo": hippo(), "camel": camel(), "buffalo": buffalo(), "fennec": fennec()}


# ---- scenery ----
def crown(rows, colour):
    """Clumps of leaves: every (x, y, rx, ry) is dark below, plain, then lit on top."""
    blob = lambda x, y, rx, ry, c: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{c}"/>'  # noqa: E731
    dark, light = mix(colour, "#10261a", .24), mix(colour, "#f4ffb0", .24)
    return ("".join(blob(x, y, rx, ry, dark) for x, y, rx, ry in rows) + "".join(blob(x, y - ry * .16, rx * .95, ry * .84, colour) for x, y, rx, ry in rows)
            + "".join(blob(x - rx * .14, y - ry * .48, rx * .62, ry * .3, light) for x, y, rx, ry in rows))


def grass(colours, n, h, spread, w=9):
    return "".join(f'<path d="M{224 + k * spread * .22 - w:.0f} 304 Q{224 + k * spread * .4:.0f} {304 - h * .6:.0f} {224 + k * spread:.0f} {304 - h * (1 - abs(k) * .4) * (.86 + i * 7 % 5 * .05):.0f} Q{224 + k * spread * .5 + w:.0f} {304 - h * .5:.0f} {224 + k * spread * .22 + w:.0f} 304Z" fill="{colours[i % len(colours)]}"/>'
                   for i in range(n) for k in ((i / (n - 1) * 2 - 1),))


def bole(d, colour, marks=""):
    return shaded("bole", d, *fur(colour), marks)


def spruce():
    tier = lambda i, y, w, h: shaded(f"t{i}", f"M224 {y - h} C{224 + w * .3:.0f} {y - h * .4:.0f} {224 + w * .7:.0f} {y - 12} {224 + w} {y} C{224 + w * .5:.0f} {y + 16} {224 - w * .5:.0f} {y + 16} {224 - w} {y} C{224 - w * .7:.0f} {y - 12} {224 - w * .3:.0f} {y - h * .4:.0f} 224 {y - h}Z", *fur("#3f7a4c"))  # noqa: E731
    return bole("M210 306 L214 200 H234 L238 306Z", "#7a5334") + "".join(tier(i, y, w, 96) for i, (y, w) in enumerate([(262, 104), (206, 88), (152, 70), (100, 50), (56, 32)]))


SCENERY = {
    "acacia": bole("M206 306 C212 250 206 212 168 160 L180 154 C204 184 214 196 222 208 C228 180 246 160 272 146 L280 154 C250 176 240 210 242 306Z", "#7a5a3c")
              + crown([(120, 146, 84, 24), (330, 140, 84, 24), (224, 118, 120, 34), (150, 116, 70, 22), (300, 110, 70, 22)], "#7f9c3e"),
    "baobab": crown([(108, 84, 44, 24), (170, 54, 48, 26), (244, 44, 50, 26), (318, 70, 48, 26), (352, 108, 34, 18), (84, 118, 30, 16)], "#7fa04a")
              + bole("M140 306 C156 270 158 200 154 160 C140 136 116 116 92 108 L98 98 C124 104 150 116 168 130 C172 100 168 80 164 62 L176 60 C188 84 196 104 204 124 C218 100 232 76 238 52 L250 54 C250 82 246 106 244 126 C266 106 292 90 316 80 L322 90 C300 106 286 132 288 164 C288 210 292 270 308 306Z", "#a88468", line("M182 180 C178 220 180 260 172 298 M224 170 C222 210 226 260 224 300 M262 184 C262 230 268 262 274 296", 3, "#7a5c46")),
    "termites": bole("M128 306 C136 260 152 236 166 200 C172 160 184 130 198 116 C206 96 222 92 230 110 C240 128 244 156 256 176 C274 190 280 220 288 246 C300 266 312 288 318 306Z", "#c07a48", line("M196 140 q-8 40 -22 70 M226 130 q4 50 -4 90 M256 200 q10 40 6 80 M190 236 q-6 30 -20 54", 4, "#8f5630") + spots([(210, 180, 6), (240, 216, 6), (188, 262, 6), (262, 272, 6)], "#6a3c20")),
    "gold-grass": grass(("#d9b04e", "#c69a3a", "#e6c46a"), 15, 160, 112) + "".join(f'<ellipse cx="{224 + k * 100}" cy="{304 - 150 * (1 - abs(k) * .4)}" rx="5" ry="14" fill="#b98a3e" transform="rotate({k * 30} {224 + k * 100} {304 - 150 * (1 - abs(k) * .4)})"/>' for k in (-.9, -.5, 0, .4, .8)),
    "green-grass": grass(("#6fa345", "#5a8a38", "#8fbf5a"), 15, 130, 112),
    "rock": bole("M60 306 C64 250 96 206 150 196 C176 150 250 142 286 184 C340 190 384 246 390 306Z", "#a89f92", line("M150 196 C158 224 150 250 134 272 M286 184 C276 214 290 240 310 256", 4, "#7f776b")),
    "red-rock": bole("M40 306 C48 236 72 196 108 190 C140 150 300 146 336 186 C376 194 398 244 408 306Z", "#c8683c", line("M74 236 C160 216 280 216 380 240 M62 268 C160 250 290 250 396 272", 5, "#9c4826")),
    "gum-tree": bole("M196 306 C210 240 196 190 176 130 L190 124 C206 150 214 172 220 190 C226 150 246 120 274 92 L284 100 C258 134 244 180 246 306Z", "#d9cfc0", spots([(214, 220, 8), (230, 256, 7), (222, 284, 6), (240, 170, 5)], "#b09a84"))
                + crown([(130, 120, 56, 34), (200, 82, 62, 38), (286, 74, 64, 38), (336, 114, 46, 28), (168, 138, 36, 20)], "#7f9f7a"),
    "grass-tree": bole("M200 306 C206 270 204 240 200 206 H248 C244 240 242 270 248 306Z", "#3f342e") + stalk([(228, 200), (232, 110), (228, 24)], 9, "#7a6238") + stalk([(231, 92), (228, 26)], 17, "#c9ac6a")
                  + "".join(f'<path d="M220 208 Q{224 + 90 * cos(a):.0f} {180 - 110 * sin(a):.0f} {224 + 150 * cos(a):.0f} {206 - 96 * sin(a) + 50 * abs(cos(a)):.0f} Q{224 + 80 * cos(a):.0f} {196 - 90 * sin(a):.0f} 228 208Z" fill="{("#5f8a4a", "#7aa35c", "#4a7340")[i % 3]}"/>' for i in range(23) for a in (pi * (i * 7 % 23) / 22,)),
    "oak": bole("M190 306 C204 270 206 240 200 196 L160 150 L172 142 L212 176 L222 110 H238 L240 176 L282 136 L292 146 L250 200 C246 240 250 270 264 306Z", "#7a5334")
           + crown([(120, 142, 62, 40), (328, 138, 62, 40), (160, 90, 70, 44), (286, 88, 70, 44), (224, 122, 80, 44), (224, 56, 76, 42)], "#6a9c44"),
    "spruce": spruce(),
    "log": bole("M60 306 C44 290 44 246 62 236 H372 C392 246 392 292 374 306Z", "#8a6040", line("M90 252 H230 M260 262 H350 M110 280 H300 M320 290 H360", 4, "#5f3f28") + '<path d="M150 222 C176 246 238 250 262 222Z" fill="#7fae4a"/>') + '<ellipse cx="66" cy="271" rx="22" ry="35" fill="#d9b48a"/><ellipse cx="66" cy="271" rx="13" ry="21" fill="none" stroke="#a87c52" stroke-width="4"/><ellipse cx="66" cy="271" rx="4" ry="7" fill="#a87c52"/>',
    "fern": "".join(feather_leaf([(224, 300), (224 + k * 60, 210 - 30 * (1 - abs(k) / 2)), (224 + k * 104, 190 + abs(k) * 34)], 46, 13, "#4f9a48" if i % 2 else "#6fb456") for i, k in enumerate((-1.5, 1.5, -.9, .9, -.3, .3))),
    "banana": bole("M202 306 C210 250 210 220 206 180 H242 C238 220 240 250 248 306Z", "#9ab05a", line("M216 190 C220 230 216 270 214 300", 3, "#6f8a3c")) + "".join(foliage(224, 190, r, h, 66, "#5fae4a" if i % 2 else "#7cc25a", "oval", 7, bend=b) for i, (r, h, b) in enumerate([(-84, 170, 40), (84, 170, -40), (-48, 190, 24), (48, 190, -24), (0, 180, 10)])),
    "reeds": "".join(stalk([(224 + k * 24, 304), (224 + k * 36, 180), (224 + k * 44, 70 + abs(k) * 22)], 6, "#7a9a4a") + stalk([(224 + k * 43, 120 + abs(k) * 22), (224 + k * 44, 76 + abs(k) * 22)], 17, "#8a5a34") for k in (-2, -1, 0, 1, 2)) + grass(("#6fa345", "#5a8a38"), 9, 150, 90),
}
