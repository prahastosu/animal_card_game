"""Red-crowned crane dancing: wings up, bill to the sky, one long leg kicked out."""
from _feather import *

WHITES = ("#f7f4ee", "#e3ddd2")
BLACKS = ("#2f2d33", "#454249")
ART = f"""{ground(top="#eef4f6", base="#cfdde3", tuft="#c9b48a")}
<g transform="translate(22 40) scale(.87)">{wing("wf", [(226, 158, 12), (290, 140, 9), (352, 118, 6), (414, 72, 3)], (80, -16), (66, 66), 16, 16, ("#cfc8bc", "#ddd6ca"), ("#ddd6ca", "#e6dfd4"), far(SNOW))}
{line("M196 192 L226 230 L286 220", 6, "#3a3a40")}<path d="M282 214 l28 -6 l-14 10 l22 4 l-26 6 l-10 -4Z" fill="#3a3a40"/>
{feathers(120, 190, 96, 168, 9, 62, 17, BLACKS)}
{shaded("body", tube((118, 190, 14), (156, 176, 32), (204, 164, 36), (236, 146, 22)), *SNOW)}
{line("M176 200 L196 246 L184 294", 7, "#4c4c54")}<circle cx="196" cy="246" r="6" fill="#4c4c54"/>{line("M184 294 l26 3 M184 294 l18 7 M184 294 l-14 5", 5, "#4c4c54")}
{shaded("neck", tube((226, 152, 17), (262, 134, 10), (282, 98, 8), (292, 62, 8)), *INKS, '<path d="M190 100 H252 C262 130 250 170 230 190 H190Z" fill="#f7f4ee"/>')}
{wing("w", [(206, 156, 16), (166, 104, 12), (110, 72, 8), (56, 34, 3)], (100, 196), (84, 78), 18, 18, ("#f7f4ee", "#ddd6ca"), ("#ffffff", "#ece6dc"), SNOW)}
{at(298, 52, -58, bill("b", 16, 0, 0, 54, 10, fur("#8a9068")) + shaded("head", "M-18 2 C-20 -12 -2 -18 10 -13 C20 -8 22 4 14 9 C2 14 -16 14 -18 2Z", *INKS, '<path d="M-16 -24 H20 V-6 C8 -8 -4 -6 -14 0Z" fill="#d9372a"/><path d="M-30 -2 C-14 0 -8 6 -10 24 H-30Z" fill="#f7f4ee"/>') + look(6, -1, 4, "#5a3418", "#1b1a1f"))}</g>
<g fill="#ffffff">{"".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((40, 120, 4), (90, 200, 3), (360, 60, 4), (400, 140, 4), (340, 170, 3), (416, 230, 3), (30, 230, 4), (380, 250, 3)))}</g>"""
save(__file__, ART)
