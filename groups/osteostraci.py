"""Cephalaspis from above, ploughing the mud: horseshoe head shield, eyes on top, no jaws."""
from _fish import *

P = [(-176, 0, 3), (-120, 4, 12), (-60, 0, 24), (0, 0, 36), (50, 0, 44)]
half = '<path d="M34 -40 C10 -56 -16 -66 -42 -62 C-34 -44 -14 -34 14 -30Z" fill="#776c57"/>'
ART = f"""<rect width="448" height="333" fill="#cfc8bb"/><g fill="#b7ad9b">{"".join(f'<ellipse cx="{(i * 83) % 448}" cy="{(i * 57 + 20) % 333}" rx="{8 + i % 4 * 5}" ry="4"/>' for i in range(20))}</g>
<g transform="translate(214 170) rotate(-14) scale(.86)"><path d="M-170 46 C-100 70 40 88 130 74 C180 60 190 20 176 -20 L120 20 L-60 30Z" fill="#a69e8d" fill-opacity=".6"/>
<path d="M-190 0 C-200 -26 -214 -34 -232 -34 C-222 -10 -216 2 -224 22 C-204 16 -190 10 -176 4Z" fill="{MARK}"/>{mirror(half)}
{shaded("body", tube(*P), *STONE, rings(P, 5, 2, MARK, 6, 40))}<path d="M-92 -3 C-70 -10 -46 -10 -34 0 C-46 10 -70 10 -92 3Z" fill="{DARK}"/>
{shaded("shield", "M-34 -76 C10 -84 70 -88 116 -60 C152 -38 162 -16 162 0 C162 16 152 38 116 60 C70 88 10 84 -34 76 C-14 62 14 46 20 32 C12 12 12 -12 20 -32 C14 -46 -14 -62 -34 -76Z", *HORN, line("M126 -40 C140 -26 146 -12 146 0 C146 12 140 26 126 40 M20 -62 C54 -66 84 -62 104 -48 M20 62 C54 66 84 62 104 48", 4, "#a39982") + f'<ellipse cx="56" rx="16" ry="9" fill="#a39982"/>')}
{eye(96, -13, 6.5, False)}{eye(96, 13, 6.5, False)}<circle cx="112" r="3" fill="{DARK}"/></g>"""
save(__file__, ART)
