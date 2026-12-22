"""Flounder matching the seabed, one eye having moved over to join the other."""
from _fish import *

SANDY = fur("#b89a68")
P = [(86, 178, 12), (134, 174, 46), (204, 170, 78), (276, 166, 70), (330, 164, 38), (356, 166, 20)]
marks = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8}" fill="{c}"/>' for x, y, r, c in ((170, 140, 10, "#8a6c40"), (220, 120, 9, "#8a6c40"), (250, 168, 12, "#8a6c40"), (196, 196, 11, "#8a6c40"), (146, 178, 8, "#8a6c40"), (240, 212, 9, "#8a6c40"), (286, 130, 8, "#8a6c40"), (206, 160, 6, "#e6d3a4"), (270, 196, 6, "#e6d3a4"), (180, 226, 6, "#e6d3a4"), (234, 142, 5, "#e6d3a4"), (156, 206, 5, "#e6d3a4"), (290, 158, 5, "#e6d3a4")))
ART = f"""<rect width="448" height="333" fill="#e0cc98"/><g fill="#cdb57c">{"".join(f'<ellipse cx="{(i * 83) % 448}" cy="{(i * 57 + 12) % 333}" rx="{6 + i % 4 * 4}" ry="{3 + i % 3}"/>' for i in range(34))}</g><g fill="#f3e6c4">{"".join(f'<circle cx="{(i * 61 + 30) % 448}" cy="{(i * 97 + 40) % 333}" r="{2 + i % 3}"/>' for i in range(22))}</g>
<g transform="rotate(-10 224 170)"><ellipse cx="222" cy="186" rx="170" ry="100" fill="#c4aa70"/>{fan("t", 96, 178, 180, 58, 66, far(SANDY), 5)}{edge("d", P, 4, 44, 26, far(SANDY), rays=2, lean=.3)}{edge("a", P, 4, 40, 26, far(SANDY), side=-1, rays=2, lean=.3)}
{shaded("body", tube(*P), *SANDY, marks + '<path d="M90 178 C150 172 220 172 256 160 C270 146 288 146 300 158" fill="none" stroke="#7a5f38" stroke-width="3"/>')}{fan("p", 272, 178, 166, 52, 32, SANDY, 5)}{line("M306 122 C290 148 292 184 310 206", 3.4, "#6b5230")}
{shaded("m", tube((338, 180, 12), (366, 184, 8)), *SANDY)}{line("M376 176 C366 186 354 190 344 188", 3.4, "#5a4426")}{look(336, 140, 11, "#e8c86c", "#5a4426")}{look(346, 168, 11, "#e8c86c", "#5a4426")}</g>
<path d="M60 262 C100 240 150 262 200 256 C180 282 100 288 60 262Z" fill="#e0cc98"/>{at(396, 60, 20, "".join(at(0, 0, a, '<path d="M0 -8 L30 0 L0 8Z" fill="#e8785c"/>') for a in range(0, 360, 72)) + '<circle r="10" fill="#e8785c"/>')}"""
save(__file__, ART)
