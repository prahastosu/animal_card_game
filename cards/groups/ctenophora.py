"""Sea gooseberry fishing in dark water, its eight comb rows breaking light into rainbows."""
from _soft import *

GLASS = ("#dff3ff", "#8fb8dc", "#5a86b4")
hues = ("#ff6b6b", "#ffb347", "#fff27a", "#7af0a0", "#6fd8ff", "#c79aff")
combs = "".join(line(f"M{x - 6} {y} h12", 5, hues[(i + k) % 6]) for k, b in enumerate((-58, -22, 22, 58)) for i, y in enumerate(range(-74, 80, 11)) for x in (round(b * cos(y / 62), 1),))
ART = f"""{deep("#14233f")}{frond([(196, 200), (150, 250), (100, 232), (52, 262), (20, 318)], 30, "#f7b8cc", 4, 3, .8, (1,))}{frond([(252, 200), (300, 262), (356, 238), (396, 270), (430, 322)], 30, "#f7b8cc", 4, 3, .8, (-1,))}
{at(224, 136, 0, f'<ellipse rx="88" ry="112" fill="#8fb8dc" fill-opacity=".18"/><g opacity=".9">{shaded("body", "M0 -96 C52 -96 76 -48 76 0 C76 52 48 92 0 96 C-48 92 -76 52 -76 0 C-76 -48 -52 -96 0 -96Z", *GLASS)}</g><path d="M-9 -88 C-14 -40 -16 0 0 60 C16 0 14 -40 9 -88Z" fill="#f3fbff" fill-opacity=".45"/>' + line("M-14 30 C-30 40 -34 56 -28 70 M14 30 C30 40 34 56 28 70", 7, "#f7b8cc") + combs + shine("M-60 -36 C-54 -60 -40 -74 -26 -82", 7, .6))}"""
save(__file__, ART)
