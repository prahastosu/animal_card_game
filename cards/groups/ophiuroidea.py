"""Brittle star rowing across the sand on five snaking arms that snap off if grabbed."""
from _soft import *

bends = ([.02, -.03, .03, -.05], [-.02, .03, -.03, .05], [.024, -.03, .02, -.04], [-.015, .03, -.035, .05], [.02, -.035, .035, -.05])


def snake(a, turns, length=178, w=11):
    """Banded arm with a comb of short spines on both sides."""
    x, y, h, n, out, spines = 224 + 22 * cos(a), 168 + 22 * sin(a), a - turns[0] * 18, 60, [], ""
    for i in range(n + 1):
        t = i / n
        r = w * (1 - t) ** .7 + 1.6
        if i % 3 == 1:
            spines += " ".join(f"M{x - k * sin(h) * r:.0f} {y + k * cos(h) * r:.0f} l{(cos(h) * .5 - k * sin(h)) * (6 + 7 * (1 - t)):.0f} {(sin(h) * .5 + k * cos(h)) * (6 + 7 * (1 - t)):.0f} " for k in (1, -1))
        out.append((x, y, r))
        h += turns[min(int(t * 4), 3)] * length / n
        x, y = x + cos(h) * length / n, y + sin(h) * length / n
    P = out[::5]
    return line(spines, 3, "#5f2f78") + shaded(f"s{a:.2f}", tube(*P), *fur("#9a5cb8"), rings(P, 9, 5, "#f0c9e0", 4, 90))


ART = f"""{floor(SANDY)}<g transform="translate(26 26) scale(.88)">{"".join(snake(radians(-80 + i * 72), b) for i, b in enumerate(bends))}{shaded("disk", "M224 124 C244 122 262 134 268 154 C274 176 264 198 244 208 C228 214 202 212 188 200 C174 186 174 160 184 142 C194 130 208 124 224 124Z", *fur("#7a3f9a"), "".join(at(224, 168, -80 + i * 72, '<path d="M0 0 C12 -12 28 -8 36 0 C28 8 12 12 0 0Z" fill="#f0c9e0"/>') for i in range(5)) + '<circle cx="224" cy="168" r="8" fill="#7a3f9a"/>')}</g>{at(60, 284, 0, '<path d="M-20 8 C-18 -12 18 -12 20 8Z" fill="#fffaf0"/>' + line("M-11 4 L-6 -5 M0 4 V-7 M11 4 L6 -5", 2, "#c0a88c"))}"""
save(__file__, ART)
