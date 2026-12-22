"""Tokay gecko climbing, seen from above: blue-grey with orange spots, wide sticky toe pads."""
from _reptile import *

SKIN = ("#9fb9c4", "#7d9dac", "#567686")
SHAPE = "M224 40 C246 42 258 58 257 78 C256 92 248 100 246 110 C262 124 268 146 264 172 C262 192 250 206 242 216 H206 C198 206 186 192 184 172 C180 146 186 124 202 110 C200 100 192 92 191 78 C190 58 202 42 224 40Z"
TAIL = [(224, 206, 17), (222, 236, 14), (236, 264, 11), (262, 278, 8), (288, 274, 5), (302, 260, 2)]


def paw(x, y, rot):
    return at(x, y, rot, "".join(at(0, 0, a, f'<path d="M0 -3 L15 -5 Q26 -6 26 0 Q26 6 15 5 L0 3Z" fill="{SKIN[1]}"/><path d="M13 -4 v8 M18 -5 v10" stroke="#567686" stroke-width="1.500"/>') for a in (-72, -36, 0, 36, 72)))


half = (paw(308, 84, -50) + shaded("arm", tube((250, 124, 13), (286, 122, 9), (306, 88, 7)), *SKIN)
        + paw(302, 236, 40) + shaded("leg", tube((248, 200, 15), (286, 198, 10), (300, 230, 7)), *SKIN))
spots_ = [(224, 58, 5), (208, 70, 4), (240, 70, 4), (224, 84, 5), (224, 116, 6), (204, 130, 5), (244, 130, 5), (224, 144, 6), (200, 156, 5), (248, 156, 5), (224, 172, 6), (204, 184, 5), (244, 184, 5), (224, 200, 5)]
ART = f"""<g transform="translate(-6 8) rotate(24 224 166)">
<g id="half">{half}</g><use href="#half" transform="matrix(-1 0 0 1 448 0)"/>
{shaded("tail", tube(*TAIL), *SKIN, rings(TAIL, 9, 4, "#567686", 8))}
{shaded("body", SHAPE, *SKIN, spots(spots_, "#e8772e"))}
<g id="eye">{look(249, 68, 6.5, "#e8c23c", "#33505e", True)}</g><use href="#eye" transform="matrix(-1 0 0 1 448 0)"/>
<circle cx="219" cy="46" r="1.600" fill="#2b3f49"/><circle cx="229" cy="46" r="1.600" fill="#2b3f49"/></g>"""
save(__file__, ART)
