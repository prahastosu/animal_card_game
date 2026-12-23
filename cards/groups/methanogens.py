"""Methanogens in swamp mud: marsh gas bubbles up and catches light as a will-o'-the-wisp."""
from _germ import *

bub = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff7f0" fill-opacity=".3" stroke="#cfeee6" stroke-width="3"/>' + shine(f"M{x - r * .5:.0f} {y} q0 {-r * .5:.0f} {r * .4:.0f} {-r * .5:.0f}", 2.6, .9)
flame = lambda x, y, s: at(x, y, 0, '<path d="M0 0 C-30 -8 -26 -40 -8 -60 C-10 -44 0 -44 4 -76 C24 -52 32 -12 0 0Z" fill="#5fa8f0"/><path d="M0 -4 C-14 -10 -12 -28 0 -44 C12 -28 14 -10 0 -4Z" fill="#dff0ff"/>', s)
reed = lambda x, h: line(f"M{x} 150 V{150 - h}", 5, "#3f5f4c") + f'<rect x="{x - 6}" y="{138 - h}" width="12" height="38" rx="6" fill="#5f402c"/>'
cells = "".join(rod([(x, y, 19), (x + 42 * cos(a), y + 42 * sin(a), 19)], c, .66, 0) for x, y, a, c in ((60, 260, .2, "#a874d0"), (156, 236, -.3, "#c08ae0"), (252, 270, .3, "#a874d0"), (346, 240, -.2, "#c08ae0"), (180, 300, .1, "#a874d0"), (372, 300, -.1, "#a874d0")))
ART = f"""<rect width="448" height="333" fill="#24344a"/><circle cx="366" cy="54" r="24" fill="#f3efd9"/>{reed(40, 74)}{reed(64, 50)}{reed(408, 60)}{reed(388, 38)}{line("M24 150 q-6 -40 -18 -60 M82 150 q4 -40 18 -56 M424 150 q6 -40 18 -60", 5, "#3f5f4c")}<path d="M0 144 H448 V212 H0Z" fill="#3f6f74"/>{line("M120 160 h50 M270 168 h60", 4, "#5f9298")}{flame(150, 134, 1)}{flame(262, 128, 1.25)}{flame(212, 100, .6)}<path d="M0 206 C120 194 320 198 448 210 V333 H0Z" fill="#4a3a30"/>{bub(150, 182, 11)}{bub(172, 162, 7)}{bub(258, 176, 13)}{bub(240, 156, 6)}{bub(320, 190, 8)}{bub(90, 186, 7)}{cells}"""
save(__file__, ART)
