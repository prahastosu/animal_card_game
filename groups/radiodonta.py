"""Anomalocaris rippling its side flaps, spiked arms reaching for a trilobite: the first big predator."""
from _soft import *

half = "".join(f'<path d="M0 {y - 9} C{w * .5:.0f} {y - 20} {w} {y - 6} {w + 6} {y + 18} C{w * .7:.0f} {y + 14} {w * .4:.0f} {y + 18} 0 {y + 13}Z" fill="{"#b7ad9b" if i % 2 else "#a39982"}"/>' + line(f"M{w * .4:.0f} {y - 3} L{w * .86:.0f} {y + 5}", 3, "#766d59") for i in range(11) for y, w in ((-62 + i * 17, 86 - abs(i - 2.5) * 6.4),))
half += "".join(f'<path d="M4 122 C{14 + i * 12} {128 - i * 6} {30 + i * 16} {146 - i * 14} {34 + i * 17} {172 - i * 18} C{18 + i * 10} {160 - i * 6} 8 146 0 134Z" fill="{c}"/>' for i, c in ((2, "#8c826c"), (1, "#a39982"), (0, "#b7ad9b")))
half += line("M26 -90 L44 -98", 9, "#8c826c") + '<ellipse cx="54" cy="-101" rx="15" ry="13" fill="#4a4030"/><circle cx="50" cy="-105" r="4" fill="#d9d2c3"/>'
half += shaded("arm", tube((14, -110, 13), (34, -140, 12), (36, -172, 9), (14, -190, 5)), *HORN, line("M10 -130 L46 -122 M18 -146 L50 -142 M20 -162 L50 -164 M20 -174 L40 -188", 3, "#6b6250")) + line("M20 -128 l-15 -6 M23 -146 l-17 -4 M26 -162 l-17 2 M20 -178 l-12 8", 5, "#4a4030")
BODY = "M0 -118 C22 -116 34 -98 34 -80 C38 -30 28 60 10 130 C6 138 -6 138 -10 130 C-28 60 -38 -30 -34 -80 C-34 -98 -22 -116 0 -118Z"
trilo = shaded("tr", "M0 -34 C24 -34 32 -16 30 -4 C28 20 14 38 0 42 C-14 38 -28 20 -30 -4 C-32 -16 -24 -34 0 -34Z", *STONE, line("M-10 -10 L-7 40 M10 -10 L7 40 M-32 -8 Q0 -2 32 -8 M-30 4 h60 M-28 14 h56 M-24 24 h48", 3.4, "#6b6250")) + '<circle cx="-13" cy="-18" r="4" fill="#2b241a"/><circle cx="13" cy="-18" r="4" fill="#2b241a"/>'
ART = f"""{floor(DUST)}<ellipse cx="184" cy="206" rx="150" ry="66" fill="#8c826c" fill-opacity=".25" transform="rotate(-22 184 206)"/>{at(186, 178, 66, flip(half) + shaded("body", BODY, *STONE, line(" ".join(f"M-40 {y} Q0 {y + 12} 40 {y}" for y in range(-70, 130, 17)), 4, "#766d59")), .98)}{at(406, 84, 50, trilo, .9)}{line("M366 62 l-12 -8 M380 118 l-6 12", 4, "#ffffff")}"""
save(__file__, ART)
