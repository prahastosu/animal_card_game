"""Manta ray gliding over the reef, seen from above: wings, mouth horns, whip tail."""
from _fish import *

INKY = fur("#3f5468")
half = shaded("w", "M96 0 C96 -14 90 -26 78 -34 C56 -70 24 -122 -26 -152 C-30 -112 -40 -70 -62 -36 C-74 -20 -80 -8 -84 0Z", *INKY, '<path d="M66 -30 C50 -34 26 -44 14 -66 C30 -62 48 -52 66 -30Z M-20 -134 C-24 -118 -30 -100 -36 -84 C-28 -98 -20 -112 -16 -122Z" fill="#dfe9ee"/>' + line("M-60 -14 C-20 -34 10 -70 -6 -112", 3, "#2a3a4a")) + shaded("h", "M82 -30 C96 -36 116 -34 126 -20 C122 -14 112 -14 104 -16 C98 -16 90 -14 86 -10Z", *far(INKY)) + '<path d="M-60 -20 C-72 -28 -86 -28 -96 -20 C-90 -10 -80 -6 -72 -6Z" fill="#2a3a4a"/>'
fishes = "".join(fish(f"f{i}", x, y, -30, .5, fur(c)) for i, (x, y, c) in enumerate(((70, 52, "#f0c03c"), (96, 66, "#f0c03c"), (60, 78, "#f0c03c"), (386, 258, "#f08a5c"), (410, 240, "#f08a5c"))))
ART = f"""<rect width="448" height="333" fill="#8fd0dc"/><g opacity=".55">{coral(50, 340, 1.3, "#e88a7a")}{coral(400, 80, 1, "#e8b05c")}{coral(380, 346, 1.2, "#b88ac4")}<ellipse cx="60" cy="120" rx="44" ry="18" fill="#7ab8a8"/></g>{fishes}
<g transform="translate(248 158) rotate(-32)">{line("M-80 0 C-120 8 -150 -8 -186 6", 5, "#2a3a4a")}{mirror(half)}<path d="M96 -12 C100 -4 100 4 96 12 L84 10 V-10Z" fill="#1b2733"/><circle cx="80" cy="-32" r="4" fill="#101820"/><circle cx="80" cy="32" r="4" fill="#101820"/><path d="M-60 -4 L-84 -12 L-80 4Z" fill="#2a3a4a"/></g>"""
save(__file__, ART)
