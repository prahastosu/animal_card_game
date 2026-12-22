"""Philippine tarsier clinging to a stem: each eye as big as its brain, pads on long fingers, bare tail."""
from _mammal import *

FUR = fur("#a87e58")
SKIN = fur("#d9a98c")
pads = lambda x, y, a, s=1.0: at(x, y, a, "".join(f'<path d="{tube((0, (i - 1.5) * 6, 3.4), (26 - abs(i - 1.5) * 3, (i - 1.5) * 10, 3))}" fill="{SKIN[1 + i % 2]}"/><circle cx="{29 - abs(i - 1.5) * 3}" cy="{(i - 1.5) * 10.5:.1f}" r="5.500" fill="{SKIN[0]}"/>' for i in range(4)), s)
TAIL = [(196, 252, 7), (170, 290, 5), (128, 302, 4), (96, 280, 4), (92, 246, 3)]
ART = f"""{shaded("stem", "M286 350 C292 240 284 110 292 -10 H326 C320 110 326 240 322 350Z", "#a9b36a", "#84904a", "#5c662f", line("M288 90 h36 M286 210 h36 M288 300 h36", 3, "#5c662f"))}{leaf(322, 92, -30, 1.7)}{leaf(290, 212, 160, 1.3)}{leaf(322, 300, -20, 1.3)}
{tailed("tail", TAIL, SKIN, '<path d="M60 220 H120 V276 H60Z" fill="#7a5638"/>')}
{shaded("body", tube((206, 250, 32), (206, 206, 42), (214, 166, 34)), *FUR, '<path d="M236 150 C250 190 246 240 226 280 H270 V150Z" fill="#ecd3b4"/>')}
{shaded("a1", tube((226, 168, 13), (262, 188, 8), (292, 176, 6)), *FUR)}{pads(290, 176, -8)}
{shaded("h", tube((204, 246, 25), (262, 222, 14), (240, 262, 9), (290, 270, 7)), *FUR)}{pads(290, 270, 4, 1.05)}
{at(214, 100, 0, ear("e1", -42, -28, -44, 17, 34, SKIN, "#c98f7c", .2) + ear("e2", 42, -28, 44, 17, 34, SKIN, "#c98f7c", .2) + shaded("head", "M0 -50 C34 -50 60 -34 60 -4 C60 28 30 48 0 50 C-30 48 -60 28 -60 -4 C-60 -34 -34 -50 0 -50Z", *FUR, '<path d="M-20 26 C-8 16 8 16 20 26 L10 54 H-10Z" fill="#ecd3b4"/>')
     + "".join(f'<circle cx="{x}" cy="-2" r="26" fill="#5a3a22"/><circle cx="{x}" cy="-2" r="23.500" fill="#e39a34"/><circle cx="{x}" cy="-2" r="23.500" fill="none" stroke="#b96f1c" stroke-width="3"/><circle cx="{x + 2}" cy="-2" r="8" fill="#17100c"/><circle cx="{x + 7}" cy="-9" r="4" fill="#fff"/>' for x in (-28, 28)) + nose(0, 24, 5, "#a5685a") + line("M-14 34 Q0 42 14 34", 2.400, "#6e4a30"))}"""
save(__file__, ART)
