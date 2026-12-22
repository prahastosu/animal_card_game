"""Burmese python wrapped around its eggs: a pile of heavy coils with giraffe-like blotches, head resting on top."""
from _reptile import *

SKIN = ("#ecd089", "#cfa75a", "#94713a")


def coil(name, x, y, rx, h, n, shift):
    """Front half of one body loop, seen from the side."""
    p = [(x - rx, y - 6, h * .8), (x - rx * .72, y + 6, h), (x - rx * .3, y + 12, h), (x + rx * .3, y + 12, h), (x + rx * .72, y + 6, h), (x + rx, y - 6, h * .8)]
    marks = "".join(f'<path d="M{a - 15:.0f} {b - h * .8:.0f} L{a + 13:.0f} {b - h * .9:.0f} L{a + 18:.0f} {b + h * .3:.0f} L{a + 2:.0f} {b + h * .7:.0f} L{a - 17:.0f} {b + h * .4:.0f}Z" fill="#7a4a24" stroke="#4f2e16" stroke-width="3" stroke-linejoin="round"/>'
                    for a, b in ((x - rx + shift + i * 2 * rx / n, y + 12 - 14 * ((i + shift / 40) / n * 2 - 1) ** 2) for i in range(n + 1)))
    return shaded(name, tube(*p), *SKIN, marks + stripe(p, -.8, 6, "#f6e6bd"))


eggs = "".join(at(x, y, a, shaded(f"e{i}", "M0 -20 C14 -20 17 -4 17 4 C17 16 9 21 0 21 C-9 21 -17 16 -17 4 C-17 -4 -14 -20 0 -20Z", "#fffaf0", "#f2e8d2", "#d2c3a2")) for i, (x, y, a) in enumerate(((160, 176, -14), (196, 166, -4), (234, 166, 6), (270, 178, 16))))
NECK = [(330, 196, 20), (346, 160, 19), (324, 128, 17), (284, 122, 15), (250, 130, 14)]
HEAD = "M-18 -20 C6 -28 34 -22 58 -10 C70 -4 76 5 71 12 C52 18 22 24 -8 22 C-24 14 -28 -12 -18 -20Z"
ART = f"""{ground(**FOREST)}{eggs}
{coil("c3", 218, 204, 108, 25, 5, 12)}{shaded("neck", tube(*NECK), *SKIN, rings(NECK, 9, 5, "#7a4a24", 3, None, 1.1, -.3) + stripe(NECK, -.8, 5, "#f6e6bd"))}{coil("c2", 216, 238, 138, 27, 6, 20)}{coil("c1", 220, 272, 160, 27, 7, 8)}
{at(252, 126, 184, forked(68, 7, 4) + shaded("head", HEAD, *SKIN, '<path d="M-30 -30 L78 -14 V2 L-30 -6Z" fill="#7a4a24"/><path d="M24 -4 L-10 24 H10 L34 2Z" fill="#7a4a24"/>') + line("M70 12 C46 14 24 16 4 17", 2.4, "#4f2e16") + look(30, -4, 5, "#c98a3a", "#4f2e16", True) + '<ellipse cx="64" cy="1" rx="2" ry="1.400" fill="#2f1c0e"/>', 1.05, -1.05)}"""
save(__file__, ART)
