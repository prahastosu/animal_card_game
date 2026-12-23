"""Peacock with its train fanned: every eye-spot is a feather."""
from _feather import *

BLUE = fur("#1f5fc0")
GREEN = ("#5aa86a", "#2f7f52", "#1f5a3c")


def eyed(a, length, s):
    return at(224, 236, a, line(f"M0 0 V{-length}", 2.400, "#8a9a3c") + f'<path d="M-14 {-length + 24} C-20 {-length - 6} -8 {-length - 20} 0 {-length - 22} C8 {-length - 20} 20 {-length - 6} 14 {-length + 24} L0 {-length + 44}Z" fill="{GREEN[abs(a) % 2]}"/><ellipse cy="{-length}" rx="{10 * s}" ry="{12 * s}" fill="#c98a3c"/><ellipse cy="{-length + 1}" rx="{7 * s}" ry="{8.5 * s}" fill="#3fb8c4"/><ellipse cy="{-length + 3}" rx="{4.5 * s}" ry="{5 * s}" fill="#1c2f7a"/>')


fan = "".join(eyed(a, 194, 1.0) for a in range(-84, 85, 12)) + "".join(eyed(a, 154, .95) for a in range(-79, 80, 14)) + "".join(eyed(a, 112, .85) for a in range(-75, 76, 15))
ART = f"""{ground(**MEADOW)}{shaded("disc", "M36 236 A188 178 0 0 1 412 236 Q224 276 36 236Z", "#4f8f5a", "#2f6b46", "#245238")}{fan}
{feathers(224, 236, 196, 344, 12, 66, 18, ("#c98a4e", "#a86c38"))}
{shank("lf", (240, 246), (248, 268), (246, 290), 13, far(fur("#4a4a50")), "#8a8074", 1.100)}{shank("l", (214, 246), (220, 270), (214, 292), 14, fur("#4a4a50"), "#a39a8c", 1.100)}
{shaded("body", tube((212, 244, 26), (222, 214, 35), (232, 178, 25), (236, 140, 13), (240, 110, 11)), *BLUE, line("M204 206 q8 7 16 0 M224 210 q8 7 16 0 M212 224 q8 7 16 0 M232 226 q8 7 14 0 M216 190 q8 7 16 0 M234 192 q6 6 12 0", 2.600, "#4f9fe0"))}
{line("M238 92 l-14 -24 M240 92 l-6 -27 M243 92 l3 -28 M246 93 l11 -25", 2, "#1f3f80")}{"".join(f'<circle cx="{x}" cy="{y}" r="4.500" fill="#3fb8c4"/>' for x, y in ((224, 66), (233, 62), (246, 62), (258, 66)))}
{at(244, 104, 4, bill("b", 11, 2, 6, 22, 11, fur("#b5aa98")) + shaded("head", "M-15 -4 C-14 -18 4 -19 13 -10 C18 -5 18 6 10 10 C0 13 -13 11 -15 -4Z", *BLUE) + '<path d="M-6 -7 C2 -13 12 -10 14 -5 C6 -6 0 -4 -6 -7Z M-4 4 C4 1 10 2 12 5 C6 8 0 8 -4 4Z" fill="#f7f4ee"/>' + look(4, -1, 3.600, "#5a3418", "#14203c"))}"""
save(__file__, ART)
