"""Koi circling a garden pond, seen from above, under the lily pads."""
from _fish import *

WHITE = ("#ffffff", "#f7f1e6", "#d3c9b8")
RED = "#e8502c"
P = [(-108, 26, 5), (-70, 8, 14), (-20, -4, 25), (36, -2, 28), (78, 8, 21), (100, 16, 13)]


def koi(n, x, y, r, s, tones, patches, sy=1):
    side = fan(n + "p1", 50, -22, -122, 44, 38, tones, 4) + fan(n + "p2", 50, 24, 122, 44, 38, tones, 4) + fan(n + "v1", -28, -18, -146, 24, 20, tones, 3) + fan(n + "v2", -28, 16, 146, 24, 20, tones, 3)
    return at(x, y, r, side + fan(n + "t1", -104, 24, 146, 52, 34, tones, 3) + fan(n + "t2", -104, 24, 176, 52, 30, tones, 3) + shaded(n, tube(*P), *tones, patches) + line("M106 6 q10 -4 12 -12 M104 26 q10 4 16 0", 3, tones[2]) + '<path d="M26 -4 C0 -14 -30 -14 -46 -2 C-28 2 0 4 26 -4Z" fill="#000" fill-opacity=".14"/>' + '<circle cx="92" cy="2" r="3.6" fill="#1c1410"/><circle cx="86" cy="28" r="3.6" fill="#1c1410"/>', s, s * sy)


pad = lambda x, y, r, s: at(x, y, r, '<path d="M0 0 L50 -14 A52 52 0 1 0 50 14Z" fill="#5a9a4c"/>' + line("M0 0 L-46 0 M0 0 L-30 -36 M0 0 L-30 36 M0 0 L10 -46 M0 0 L10 46", 2.6, "#3f7a38"), s)
flower = at(384, 74, 0, "".join(at(0, 0, a, '<path d="M0 0 C10 -10 24 -10 32 0 C24 10 10 10 0 0Z" fill="#f7b8cc"/>') for a in range(0, 360, 45)) + '<circle r="9" fill="#f7d04c"/>')
ART = f"""<rect width="448" height="333" fill="#6fa8a4"/><g fill="none" stroke="#8fc0bb" stroke-width="3"><ellipse cx="210" cy="60" rx="50" ry="18"/><ellipse cx="210" cy="60" rx="28" ry="10"/></g>
{koi("a", 170, 140, -18, 1.15, WHITE, f'<path d="M110 -20 C80 -26 62 -10 66 6 C74 24 96 20 110 14Z M36 -40 C10 -36 0 -10 10 4 C24 16 44 6 48 -10Z M-30 -40 C-50 -30 -56 0 -40 10 C-26 14 -16 0 -20 -14Z" fill="{RED}"/>')}
{koi("b", 280, 236, 168, 1.1, fur("#f0922c"), '<path d="M40 -40 C20 -30 20 -6 34 2 C50 -4 54 -20 52 -40Z M-20 -10 C-36 -6 -44 10 -32 24 L-6 30 C-6 10 -8 -6 -20 -10Z M84 6 C76 14 76 22 84 30 L96 34 V10Z" fill="#2f2d33"/>')}
{pad(384, 74, 160, 1.15)}{pad(56, 284, -30, 1.1)}{pad(438, 164, 90, .7)}{flower}"""
save(__file__, ART)
