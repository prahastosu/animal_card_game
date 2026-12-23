"""Acorn barnacles at high tide: shrimps glued down by the head, sweeping up food with their legs."""
from _feather import swell
from _bug import *

SHELL = ("#ffffff", "#e3dfd4", "#aba596")


def barnacle(n, x, y, s, open_=True):
    fan_ = "".join(line(f"M{i * 3} -66 C{i * 9} -100 {i * 15} -124 {i * 17} {-138 + abs(i) * 7} q{8 if i >= 0 else -8} -10 {16 if i >= 0 else -16} -4", 5, "#6b5a78") for i in range(-3, 4)) if open_ else ""
    lid = '<path d="M-19 -66 L-7 -86 L-3 -62Z M19 -66 L7 -86 L3 -62Z" fill="#c9c2b0" stroke="#8f8872" stroke-width="2"/>' if open_ else '<path d="M-18 -66 L0 -78 L18 -66 L0 -58Z" fill="#c9c2b0" stroke="#8f8872" stroke-width="2"/><path d="M0 -78 V-58" stroke="#8f8872" stroke-width="2"/>'
    return at(x, y, 0, shaded(n, "M-70 8 C-66 -30 -50 -58 -30 -72 C-14 -66 14 -66 30 -72 C50 -58 66 -30 70 8Z", *SHELL, line("M-16 -66 L-28 10 M16 -66 L28 10 M-38 -56 L-54 8 M38 -56 L54 8", 4, "#aba596")) + '<ellipse cy="-66" rx="22" ry="9" fill="#4f463c"/>' + fan_ + lid, s, s * .88)


ART = f"""{swell(24, "#a4d4dc")}<path d="M-10 343 V268 C40 236 100 250 150 236 C220 216 300 214 350 236 C400 250 430 240 458 252 V343Z" fill="#6f7884"/><path d="M-10 268 C40 236 100 250 150 236 C220 216 300 214 350 236 C400 250 430 240 458 252 V266 C430 254 400 264 350 250 C300 228 220 230 150 250 C100 264 40 250 -10 282Z" fill="#8f99a4"/>
{barnacle("b", 78, 264, .78)}{barnacle("c", 356, 250, .9)}{barnacle("a", 214, 250, 1.35)}{barnacle("d", 140, 290, .55, False)}{barnacle("e", 300, 296, .6, False)}{barnacle("f", 416, 300, .5, False)}<g fill="#e88a4c">{"".join(f'<circle cx="{x}" cy="{y}" r="3.500"/>' for x, y in ((290, 60), (322, 86), (340, 50), (136, 90), (166, 60), (400, 90), (60, 100)))}</g>"""
save(__file__, ART)
