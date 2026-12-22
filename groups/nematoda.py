"""C. elegans under the microscope: 959 cells, see-through, laying eggs as it slides through bacteria."""
from _soft import *

P = [(28, 226, 2), (70, 182, 11), (124, 150, 19), (184, 180, 23), (236, 226, 23), (296, 214, 20), (340, 158, 16), (376, 116, 10), (388, 104, 7)]
s = smooth(P)
path = lambda a, b, off=0: "M" + " L".join(f"{x + nx * off:.0f} {y + ny * off:.0f}" for x, y, _, nx, ny in s[a:b])
n = len(s)
bulb = lambda f, r: "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#c98a5c"/>' for x, y, *_ in (s[int(n * f)],))
egg = lambda k, x, y, r: at(x, y, r, shaded(k, "M-17 0 C-17 -14 17 -14 17 0 C17 14 -17 14 -17 0Z", *fur("#f3dca0")) + '<circle cx="-5" r="5" fill="#d9a85c"/><circle cx="6" r="5" fill="#d9a85c"/>')
ART = f"""{water("#d9e0c4")}<circle cx="224" cy="166" r="214" fill="#eef2dc"/><g fill="#b8c78c">{"".join(at((i * 97 + 30) % 448, (i * 61 + 20) % 333, i * 47, '<rect x="-7" y="-3" width="14" height="6" rx="3"/>') for i in range(34))}</g>
<path d="{path(0, n)}" fill="none" stroke="#c3cca4" stroke-width="10" transform="translate(4 26)" opacity=".5"/>{shaded("body", tube(*P), "#ffffff", "#dbe8d6", "#94ab94", line(path(8, int(n * .74), 3), 13, "#b8a06c") + line(path(int(n * .74), n - 3), 6, "#c98a5c") + bulb(.76, 9) + bulb(.86, 7))}
{egg("e1", 200, 188, 40)}{egg("e2", 228, 214, 44)}{egg("e3", 262, 222, 0)}{egg("e4", 220, 284, 20)}{egg("e5", 262, 292, -30)}{shine(path(14, 26, -9), 5, .8)}"""
save(__file__, ART)
