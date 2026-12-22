"""Tyrannosaurus rex striding and roaring: huge deep skull, thick neck, heavy body, tiny two-fingered arms."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, body, eye, leg, line, teeth

BODY = [(4, 104, 3), (50, 122, 15), (104, 138, 27), (160, 148, 40), (214, 152, 47), (258, 136, 42), (288, 108, 35), (306, 88, 32)]
SKULL = "M-26 -22 C-20 -44 4 -52 26 -46 C34 -52 46 -50 50 -42 C74 -42 100 -36 114 -22 C122 -12 122 4 114 10 C92 8 72 14 50 10 C34 8 20 14 8 20 C-14 26 -32 4 -26 -22Z"
JAW = "M-14 4 C6 12 24 4 44 2 C68 0 90 -4 104 -6 C110 2 106 14 94 18 C66 28 26 34 -2 26 C-16 22 -20 12 -14 4Z"
BACK = """<path d="M0 90 L104 104 L214 98 L250 84 L280 30 L330 70 C300 96 292 124 262 130 L250 118 L236 140 L218 122 L198 142 L180 122 L156 142 L138 122 L112 140 L96 122 L72 132 L58 116 L0 106Z" fill="#776c57"/>"""
EDGE = '<g stroke="#8c826c" stroke-width="1" stroke-linejoin="round">'  # keeps pale teeth visible on the pale panel

ART = f"""{ground()}
{leg("far", (206, 166), (246, 204), (234, 246), (272, 286), 33, far=True, s=1.3)}
{arm("arm2", (284, 160), (294, 174), (306, 174), 6, 2, rot=20, reach=5, nail=6, far=True)}
{body("body", BODY, BACK)}
{leg("near", (172, 158), (198, 214), (148, 246), (150, 286), 41, s=1.45)}
<path d="M320 80 L418 70 C398 84 390 104 402 134 L330 140 L320 124Z" fill="#4a4336"/><path d="M286 84 L336 80 C326 94 326 108 336 126 L296 126Z" fill="#8c826c"/><path d="M340 122 C350 104 374 104 388 126 L376 134 H342Z" fill="#8c7f72"/>
{at(312, 112, 18, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + EDGE + teeth(100, -5, 40, 3, 7, -11) + "</g>", .96)}
{at(312, 74, -6, EDGE + teeth(114, 8, 48, 9, 7, 15) + "</g>" + shaded("skull", SKULL, *STONE) + line("M112 9 C92 7 72 13 50 9 C36 7 26 10 16 15") + line("M58 -28 C70 -22 76 -12 74 0 M4 -20 C14 -16 18 -4 10 6", 3) + eye(36, -26, 5.4) + '<ellipse cx="108" cy="-13" rx="3.500" ry="2.500" fill="#2f2a1e"/>', .98)}
{arm("arm", (270, 166), (276, 184), (290, 188), 8, 2, rot=30, reach=6, nail=7)}"""
save(__file__, ART)
