"""Venus flytrap about to close on a fly; a sundew glitters behind."""
from _plant import *


def trap(x, y, r, s, shut=False):
    """Two toothed lobes hinged along the middle, seen from the front like an open mouth."""
    if shut:
        return at(x, y, r, line(" ".join(f"M{-30 + 12 * i} -84 L{-36 + 14 * i} -108" for i in range(6)), 5, "#a8cf6c") + '<path d="M0 0 C-44 -6 -56 -60 -36 -88 C-14 -96 14 -96 36 -88 C56 -60 44 -6 0 0Z" fill="#7fae4c"/><path d="M0 0 C44 -6 56 -60 36 -88 C24 -94 12 -94 2 -94 C16 -60 14 -26 0 0Z" fill="#5f8f3c"/>', s)
    teeth = line(" ".join(f"M{84 * cos(radians(a)):.0f} {-74 * sin(radians(a)):.0f} L{112 * cos(radians(a)):.0f} {-106 * sin(radians(a)):.0f}" for a in range(14, 170, 14)), 6, "#a8cf6c")
    jaw = lambda c: teeth + '<path d="M-88 4 C-94 -56 -46 -82 0 -82 C46 -82 94 -56 88 4Z" fill="#7fae4c"/>' + f'<path d="M-78 4 C-83 -50 -41 -73 0 -73 C41 -73 83 -50 78 4Z" fill="#dcd67c"/><path d="M-66 4 C-68 -40 -34 -58 0 -58 C34 -58 68 -40 66 4Z" fill="#f0a487"/><path d="M-48 4 C-50 -28 -26 -42 0 -42 C26 -42 50 -28 48 4Z" fill="{c}"/>'
    hairs = line("M-34 -14 q-8 -10 -6 -24 M34 -14 q8 -10 6 -24", 2.2, "#fff0d0")
    return at(x, y, r, at(0, 0, 0, jaw("#d9566a") + hairs) + at(0, 0, 0, jaw("#e0707c") + hairs, 1, -.52) + line("M-82 2 H82", 7, "#8a1c34"), s)


fly = at(218, 166, -8, '<ellipse cx="-16" cy="-12" rx="19" ry="9" fill="#e6f1f7" fill-opacity=".9" transform="rotate(24)"/><ellipse cx="16" cy="-12" rx="19" ry="9" fill="#e6f1f7" fill-opacity=".9" transform="rotate(-24)"/>' + line("M-9 6 l-10 9 M9 6 l10 9 M0 10 v11", 3, "#2a2a30") + '<ellipse cy="2" rx="12" ry="14" fill="#3a3f4a"/><circle cx="-7" cy="-12" r="6" fill="#c9382c"/><circle cx="7" cy="-12" r="6" fill="#c9382c"/>')
dew = lambda x, y, r, s: at(x, y, r, line("M0 0 V-90", 6, "#c9704c") + "".join(line(f"M0 -108 L{34 * cos(radians(a)):.0f} {-108 + 34 * sin(radians(a)):.0f}", 3, "#e0506a") + f'<circle cx="{38 * cos(radians(a)):.0f}" cy="{-108 + 38 * sin(radians(a)):.0f}" r="5" fill="#ffd9e6"/>' for a in range(0, 360, 24)) + '<circle cy="-108" r="20" fill="#c96a4c"/>', s)
ART = f"""{close("#cfe0c4", "#e4eedb")}{dew(60, 318, -14, 1)}{dew(110, 320, 10, .8)}{dew(400, 318, 12, 1)}{line("M220 330 C216 290 222 270 224 226 M200 330 C160 310 130 290 110 262 M250 330 C300 312 340 290 356 264", 17, "#8fbf54")}{trap(224, 190, -6, 1)}{trap(108, 264, -28, .62, True)}{trap(360, 244, 14, .56)}{fly}<path d="M-10 312 C100 292 330 296 458 312 V343 H-10Z" fill="#6f5038"/><path d="M-10 312 C100 292 330 296 458 312 V322 C330 306 100 302 -10 322Z" fill="#8fae4c"/>"""
save(__file__, ART)
