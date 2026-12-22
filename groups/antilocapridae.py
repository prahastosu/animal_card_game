"""Pronghorn racing over the prairie: white rump and throat bars, forked black horns."""
from _mammal import *

FUR = fur("#c98a4c")
WHITE = "#fdf6e8"
BLACK = ("#5c5250", "#2f2826", "#1b1615")
BODY = [(100, 150, 30), (140, 142, 41), (196, 146, 43), (250, 138, 38)]
NECK = [(238, 138, 32), (276, 110, 22), (304, 76, 17)]
ART = f"""{ground(**SAVANNA)}<path d="M54 296 q-20 -16 -46 -4 v8 h56Z M130 296 q-14 -12 -30 0Z" fill="#dcc48c"/>
<g transform="translate(30 41) scale(0.86)">{hoof("hf", [(122, 164), (96, 200), (56, 204), (26, 226)], 17, far(FUR), rot=66)}{hoof("af", [(254, 156), (306, 172), (344, 156), (372, 172)], 13, far(FUR), rot=-44)}
{trunk("body", BODY, FUR, WHITE, f'<path d="M60 100 H100 C116 124 116 156 96 184 H60Z" fill="{WHITE}"/>', low=.8, deep=.62)}<path d="M80 126 C66 118 56 122 52 132 C62 136 72 140 80 140Z" fill="{WHITE}"/>
{shaded("neck", tube(*NECK), *FUR, f'<path d="M270 150 L304 122 L310 134 L280 164Z M288 124 L316 96 L322 110 L298 134Z" fill="{WHITE}"/>')}
{hoof("h", [(108, 158), (108, 212), (70, 232), (40, 260)], 29, FUR, rot=60)}{hoof("a", [(238, 156), (284, 198), (326, 200), (354, 222)], 21, FUR, rot=-30)}
{at(322, 60, 14, curved("h2", [(6, -22, 7), (10, -44, 7), (6, -62, 5), (-6, -72, 1.500)], far(BLACK)) + shaded("head", "M-28 -10 C-24 -28 0 -30 14 -22 C32 -14 54 -4 64 4 C68 14 58 20 48 19 C30 22 8 22 -8 20 C-26 18 -34 4 -28 -10Z", *FUR, f'<path d="M-10 10 C8 0 34 8 70 12 V34 H-20Z" fill="{WHITE}"/><path d="M30 -20 C40 -8 52 -2 70 2 V-20Z" fill="#33271f"/>') + ear("e", -20, -14, -40, 7, 24, FUR, WHITE, .7) + '<path d="M0 -42 C12 -46 24 -44 30 -52 C30 -38 18 -32 4 -32Z" fill="#2f2826"/>' + curved("h1", [(0, -20, 8), (2, -44, 8), (-4, -64, 5), (-18, -74, 1.500)], BLACK) + look(12, -10, 5.500, "#24160f", "#5a3a22") + nose(62, 5, 4.600, "#1b1615") + line("M56 14 C48 16 42 15 34 12", 2, "#6b4a2e"), 1.0)}</g>"""
save(__file__, ART)
