"""Bluefin tuna at full speed: rigid torpedo, sickle tail, yellow finlets, warm blood."""
from _fish import *

BLUE = fur("#2f4f7a")
YEL = "#f0c02c"
P = [(66, 170, 5), (108, 168, 17), (176, 166, 45), (246, 168, 54), (312, 174, 38), (362, 182, 9)]
s_ = smooth(P)
finlets = "".join(at(round(x + nx * r * d, 1), round(y + ny * r * d, 1), 0, f'<path d="M7 0 L-10 {-9 * d} L-5 {2 * d}Z" fill="{YEL}"/>') for d in (1, -1) for x, y, r, nx, ny in s_[6:19:3])
ART = f"""<rect width="448" height="333" fill="#8fcbdc"/>{line("M20 60 H110 M8 100 H60 M30 262 H120 M10 230 H50 M300 60 H380 M330 286 H410", 5, "#c3e6ef")}
<path d="M70 164 C52 132 30 92 6 74 C12 112 26 146 46 170 C28 196 16 228 12 262 C36 240 58 206 70 176Z" fill="#26405f"/>{finlets}{blade("d1", 252, 116, 6, 60, 42, 30, far(BLUE))}{at(184, 126, 0, f'<path d="M16 6 C6 -18 -16 -42 -40 -52 C-34 -30 -22 -10 -12 6Z" fill="{YEL}"/>')}{at(176, 210, 0, f'<path d="M16 -6 C6 18 -16 42 -40 52 C-34 30 -22 10 -12 -6Z" fill="{YEL}"/>')}
{trunk("body", P, BLUE, None, '<path d="M40 172 C140 164 260 170 380 186 V260 H40Z" fill="#dfe8ec"/><path d="M40 172 C140 164 260 170 380 186" fill="none" stroke="#7fa0c0" stroke-width="7"/>' + line("M168 176 q6 14 0 28 M190 178 q6 14 0 30 M212 180 q6 14 0 30", 3, "#b9c9d3"))}
{fan("p", 292, 182, 172, 72, 22, far(BLUE), 0)}{fan("v", 272, 216, 142, 30, 16, far(BLUE), 0)}{line("M304 142 C292 162 292 186 304 208", 3.2, "#1c3350")}{line("M366 186 C350 194 338 196 326 194", 3, "#1c3350")}{look(336, 172, 7, "#f3f1e6", "#1c3350")}
<path d="M52 164 L74 158 L74 178 L52 174Z" fill="{YEL}"/>"""
save(__file__, ART)
