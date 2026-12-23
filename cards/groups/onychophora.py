"""Velvet worm hosing a cricket with twin jets of glue on the night-time forest floor."""
from _soft import *

BLU = fur("#4f6fa0")
P = [(26, 236, 8), (70, 226, 19), (130, 216, 22), (190, 218, 22), (244, 206, 22), (280, 184, 20), (298, 168, 14)]
s = smooth(P)
feet = lambda tones, dx: "".join(at(x + dx, y + r - 8, -6 + 12 * (i % 2), f'<path d="M-9 -4 L-7 32 C-6 40 8 40 9 32 L10 -4Z" fill="{tones[1]}"/>' + line("M-5 14 h12 M-5 23 h12", 2.4, tones[2]) + f'<ellipse cx="2" cy="37" rx="11" ry="4.500" fill="{tones[2]}"/>') for i, (x, y, r, *_) in enumerate(s[6:44:5]))
ART = f"""<rect width="448" height="333" fill="#23344a"/>{line("M60 -10 V240 M390 -10 V250", 34, "#1b2838")}{ground("#6a5a44", "#4c3f30", tufts=())}{leaf(60, 314, -10, 1.5, "#a8643c", "#6f3c20")}{leaf(330, 318, 190, 1.4, "#b87a3c", "#7a4a20")}
<g transform="translate(0 24)">{feet(far(BLU), 13)}{shaded("body", tube(*P), *BLU, dots(P, 2, 3, "#f0a05c", .3, 4, 44) + dots(P, 3, 2.4, "#a9c4e8", -.35, 4, 44) + rings(P, 4, 1, "#3c5680", 4, 46))}{feet(BLU, 0)}
{line("M300 156 C312 132 326 122 344 118 M290 158 C294 132 302 116 318 104", 7, "#4f6fa0")}<circle cx="292" cy="164" r="4.500" fill="#11151c"/><circle cx="291" cy="163" r="1.500" fill="#fff"/>
{line("M308 172 C330 160 338 190 354 176 C366 168 372 184 392 176 M308 180 C326 188 340 202 354 196 C370 190 380 210 398 202", 5, "#f3f7fb")}{at(394, 238, 6, line("M10 4 L26 -40 L40 38 M-16 12 L-24 34 M0 14 L-4 36", 6, "#6f8a3c") + shaded("cr", tube((-32, 0, 13), (0, 0, 15), (34, 6, 7)), *fur("#8fae4c")) + facet(-34, -4, 5, 6, "#241a18") + line("M-38 -10 C-50 -30 -40 -44 -26 -48", 3, "#6f8a3c"))}{line("M376 226 C380 210 396 222 402 206 M388 252 C398 236 408 250 416 232 M364 236 C372 224 380 240 390 230", 5, "#f3f7fb")}</g>"""
save(__file__, ART)
