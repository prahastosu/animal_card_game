"""Greater horseshoe bat in flight: the horseshoe-shaped nose leaf beams its sonar at a moth."""
from _mammal import *

FUR = fur("#a87a5a")
WING = ("#8f7268", "#6b5049", "#493530")
half = f"""{shaded("w", "M14 -20 C44 -54 74 -82 104 -92 C146 -86 182 -56 206 -6 C182 -14 164 -8 156 12 C138 -2 116 2 106 24 C88 12 66 18 58 42 C44 36 30 40 18 52Z", *WING, line("M104 -92 C126 -64 146 -30 156 12 M104 -92 C110 -56 112 -16 106 24 M104 -92 C86 -52 68 -4 58 42", 3, "#8f7268"))}
<path d="{tube((16, -14, 9), (62, -46, 6), (104, -92, 5))}" fill="{FUR[2]}"/><path d="{tube((104, -92, 4), (160, -66, 3), (206, -6, 1))}" fill="#493530"/>{claw(104, -94, -80, 12, 3, "#33231e")}{line("M14 60 L22 80 M20 78 l-5 8 M22 80 l1 9 M22 79 l6 7", 4, "#493530")}"""
waves = "".join(f'<path d="M{-r * .6:.0f} {r * .8:.0f} A{r} {r} 0 0 0 {r * .6:.0f} {r * .8:.0f}" fill="none" stroke="#c98aa0" stroke-width="4" stroke-linecap="round" stroke-opacity="{1 - i * .2:.1f}"/>' for i, r in enumerate((50, 64)))
MOTH = '<path d="M0 0 C-10 -18 -30 -20 -34 -10 C-34 2 -18 8 0 4Z M0 0 C10 -18 30 -20 34 -10 C34 2 18 8 0 4Z" fill="#e6d2a8"/><path d="M0 4 C-10 4 -22 10 -20 18 C-12 22 -2 14 0 6Z M0 4 C10 4 22 10 20 18 C12 22 2 14 0 6Z" fill="#cdb483"/><ellipse cy="4" rx="4" ry="12" fill="#8a6d44"/><path d="M-1 -7 L-9 -18 M1 -7 L9 -18" stroke="#8a6d44" stroke-width="2" stroke-linecap="round"/>'
ART = f"""{at(226, 292, 12, MOTH, .95)}
<g transform="translate(224 144)"><g id="half">{half}</g><use href="#half" transform="scale(-1 1)"/>
<path d="M-18 40 C-24 62 -10 76 0 84 C10 76 24 62 18 40Z" fill="#6b5049"/>{shaded("body", "M0 -30 C28 -30 34 0 30 28 C24 56 10 70 0 72 C-10 70 -24 56 -30 28 C-34 0 -28 -30 0 -30Z", *FUR, '<path d="M0 0 C16 4 18 30 0 60 C-18 30 -16 4 0 0Z" fill="#dcb896"/>')}
{ear("e1", -27, -56, -28, 17, 46, FUR, "#d99a8c", .75)}{ear("e2", 27, -56, 28, 17, 46, FUR, "#d99a8c", .75)}
{shaded("head", "M0 -78 C28 -78 44 -58 42 -36 C40 -12 20 2 0 2 C-20 2 -40 -12 -42 -36 C-44 -58 -28 -78 0 -78Z", *FUR)}
<path d="M-19 -18 C-24 -42 -10 -52 0 -70 C10 -52 24 -42 19 -18 C14 -8 6 -8 5 -16 C4 -24 -4 -24 -5 -16 C-6 -8 -14 -8 -19 -18Z" fill="#e8a898" stroke="#b8705f" stroke-width="2"/><path d="M0 -60 V-34 M-9 -34 Q0 -26 9 -34" stroke="#b8705f" stroke-width="2.500" fill="none"/>
{look(-26, -42, 4, "#17100c", "#17100c")}{look(26, -42, 4, "#17100c", "#17100c")}{line("M-12 -4 Q0 2 12 -4", 2.400, "#6b4634")}<g transform="translate(0 50)">{waves}</g></g>"""
save(__file__, ART)
