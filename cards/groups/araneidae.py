"""Garden spider head-down at the hub of its orb web, legs paired into an X."""
from _bug import *

SILK = "#8fa0c4"
spokes = [(a, 186 if a % 45 else 206) for a in range(0, 360, 20)]
pt = lambda a, r: f"{224 + r * 1.12 * cos(radians(a)):.0f} {166 + r * .9 * sin(radians(a)):.0f}"
web = line(" ".join(f"M224 166 L{pt(a, 280)}" for a in range(0, 360, 20)), 2, SILK) + line(" ".join("M" + " ".join(f"{'L' if a == 0 else 'Q'}{'' if a == 0 else pt(a - 10, r * .95) + ' '}{pt(a, r)}" for a in range(0, 361, 20))[1:] for r in range(34, 230, 19)), 1.8, SILK)
YEL = ("#fff0a0", "#f5cf3a", "#c79a1c")
half = "".join(legs([p], 9, ("", "#2b2622", "#2b2622")) + line(f"M{p[1][0]} {p[1][1]} L{(p[1][0] + p[2][0]) / 2:.0f} {(p[1][1] + p[2][1]) / 2:.0f}", 6, "#e88a3c") for p in ([(8, 46), (40, 84), (74, 128)], [(10, 42), (52, 70), (96, 104)], [(10, 34), (32, 20), (52, 14)], [(9, 30), (46, -22), (84, -92)]))
ART = f"""{web}{line("M224 250 l-9 10 l18 8 l-18 8 l18 8 l-18 8 l18 8 l-9 8", 6, "#ffffff")}{at(224, 148, 0, f'''{flip(half)}{shaded("abdomen", "M0 -88 C20 -88 40 -58 40 -30 C40 4 20 26 0 26 C-20 26 -40 4 -40 -30 C-40 -58 -20 -88 0 -88Z", *YEL, line("M-50 -58 q50 14 100 0 M-50 -34 q50 14 100 0 M-50 -10 q50 14 100 0", 9, "#2b2622"))}{oval("chest", 0, 38, 15, 18, ("#ffffff", "#d9d6cc", "#a39f94"))}<g fill="#2b2622"><circle cx="-4" cy="50" r="2.6"/><circle cx="4" cy="50" r="2.6"/></g>''')}"""
save(__file__, ART)
