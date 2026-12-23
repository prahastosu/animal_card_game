"""Giardia, the parasite that seems to stare back: two nuclei, a sucker disc and eight whips."""
from _germ import *


def gia(x, y, r, s, c="#8fbf5c"):
    d = "M0 -92 C50 -92 70 -54 66 -14 C60 40 28 72 0 100 C-28 72 -60 40 -66 -14 C-70 -54 -50 -92 0 -92Z"
    w = germ(c)[2]
    eye_ = "".join(f'<ellipse cx="{k * 25}" cy="-34" rx="18" ry="22" fill="#fbfff0" stroke="{w}" stroke-width="4"/><circle cx="{k * 25}" cy="-32" r="9" fill="#5a2a8f"/>' for k in (1, -1))
    return at(x, y, r, "".join(at(0, 0, 0, whip(44, -50, -30, 86, w, 8, 36) + whip(60, 0, 14, 80, w, 8, 36) + whip(26, 62, 50, 74, w, 8, 34), k, 1) for k in (1, -1)) + whip(4, 92, 80, 60, w, 6, 30) + whip(-4, 92, 100, 60, w, 6, 30) + skin(d, c, 6) + f'<path d="M0 -76 C38 -76 52 -48 48 -20 C40 6 16 10 0 4 C-16 10 -40 6 -48 -20 C-52 -48 -38 -76 0 -76Z" fill="{mix(c, "#ffffff", .2)}"/>' + eye_ + line("M-4 -20 V84 M4 -20 V84", 3, w) + line("M-14 32 C-4 24 8 40 18 30", 6, "#6f4fa8"), s)


ART = f"""<rect width="448" height="333" fill="#f7ddd0"/>{"".join(f'<path d="M{x - 34} 343 V{y} C{x - 34} {y - 40} {x + 34} {y - 40} {x + 34} {y} V343Z" fill="{c}"/>' for x, y, c in ((20, 268, "#eda592"), (96, 290, "#e8947f"), (172, 276, "#eda592"), (248, 292, "#e8947f"), (324, 276, "#eda592"), (400, 288, "#e8947f")))}{gia(224, 150, 0, 1.16)}{gia(74, 130, -22, .62, "#a8c96c")}{gia(382, 146, 24, .62, "#a8c96c")}"""
save(__file__, ART)
