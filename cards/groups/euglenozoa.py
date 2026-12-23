"""Euglena, a green cell with a red eyespot that swims toward light, and the trypanosome of sleeping sickness."""
from _germ import *

G = "#5fae4c"
body = "M70 236 C96 176 160 118 236 96 C274 86 300 92 306 112 C312 136 288 158 254 176 C196 206 130 222 70 236Z"
chl = "".join(at(x, y, r, '<ellipse rx="15" ry="7" fill="#2f7f3a"/>') for x, y, r in ((140, 186, -30), (168, 160, -40), (200, 132, -20), (176, 192, -10), (208, 166, 10), (236, 160, -30), (232, 118, -10), (116, 212, -24)))
tryp = at(300, 252, -8, '<path d="M-96 20 C-80 -10 -70 -34 -52 -22 C-34 -8 -26 -30 -8 -34 C12 -36 20 -12 40 -20 C60 -28 72 -14 92 -26 C70 14 30 20 0 18 C-30 14 -60 10 -96 20Z" fill="#e0b8f0" stroke="#7a4fa8" stroke-width="3"/>' + skin("M-96 20 C-70 -4 -50 6 -30 -6 C-6 -18 20 6 44 -6 C62 -14 78 -14 92 -26 C74 14 34 26 0 22 C-30 18 -60 14 -96 20Z", "#a874d0", 4) + nucleus(4, 8, 9, "#5a2a8f") + '<circle cx="-68" cy="10" r="4" fill="#5a2a8f"/>' + whip(92, -26, -20, 52, "#7a4fa8", 7, 30))
rbc = lambda x, y, r: f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .82:.0f}" fill="#e0687a"/><ellipse cx="{x}" cy="{y}" rx="{r * .5:.0f}" ry="{r * .36:.0f}" fill="#c94a5f"/>'
ART = f"""<rect width="448" height="333" fill="#d3ecd9"/><path d="M448 150 C330 190 190 240 120 343 H448Z" fill="#fbdcd6"/>{rbc(404, 200, 30)}{rbc(210, 304, 30)}{rbc(410, 306, 34)}{whip(300, 104, -28, 130, "#3f7f3a", 10, 44)}{skin(body, G, 6, "")}{line("M96 218 C150 170 200 130 262 104 M112 222 C180 196 230 176 284 140", 2.6, "#a8dc94")}{chl}{nucleus(262, 138, 14, "#3f6fa8")}<ellipse cx="288" cy="110" rx="9" ry="7" fill="#e0382c"/>{tryp}"""
save(__file__, ART)
