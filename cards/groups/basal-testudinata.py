"""Proganochelys: an early turtle that could not hide, with a spiked neck, knobbly shell and clubbed tail."""
from _reptile import *

SHELL = "M88 214 C92 150 150 108 220 108 C286 108 330 148 338 212 C300 232 130 234 88 214Z"
NECK = [(306, 208, 25), (342, 190, 20), (362, 178, 18)]
HEAD = "M-18 -18 C-2 -32 24 -30 40 -18 C50 -10 54 0 50 10 C44 18 32 20 20 20 C6 22 -10 22 -18 16 C-28 6 -28 -10 -18 -18Z"
TAIL = [(104, 220, 14), (70, 230, 10), (44, 226, 8), (28, 214, 9)]
plates_ = "".join(f'<path d="{d}" fill="#8c826c" stroke="#5f5747" stroke-width="3" stroke-linejoin="round"/>' for d in ("M186 112 H250 L262 148 L218 164 L176 148Z", "M118 142 L182 114 L172 150 L140 180 L100 184Z", "M254 114 L306 142 L330 184 L292 180 L266 150Z", "M144 184 L176 154 L216 168 L212 210 L150 212Z", "M222 168 L262 154 L290 184 L288 210 L220 210Z"))
ART = f"""{ground()}
{limb("hf", [(150, 220), (142, 256), (152, 288)], 20, STONE_FAR, 4, 6, 9, 16)}{limb("af", [(294, 218), (306, 254), (298, 288)], 19, STONE_FAR, 4, 6, 9, 16)}
{"".join(spike(x, y, a, 17, 6) for x, y, a in ((22, 210, 214), (30, 202, 270), (18, 220, 170), (44, 216, 268), (62, 220, 262), (82, 214, 256)))}{shaded("tail", tube(*TAIL), *STONE)}
{"".join(spike(x, y, a, 18, 6) for x, y, a in ((318, 186, -112), (332, 176, -106), (346, 168, -100)))}{shaded("neck", tube(*NECK), *STONE, stripe(NECK, -.7, 12, CREAM))}
{shaded("belly", "M112 212 H316 C312 240 284 248 214 248 C144 248 116 240 112 212Z", CREAM, "#b7ad97", "#8c826c")}
{shaded("shell", SHELL, *STONE, plates_)}{"".join(at(x, y, a, '<path d="M-8 -7 L13 0 L-8 7Z" fill="#665d4b"/>') for x, y, a in ((94, 216, 160), (118, 224, 128), (150, 229, 104), (184, 231, 94), (218, 232, 90), (252, 231, 86), (286, 227, 72), (318, 220, 50), (336, 212, 24)))}
{limb("h", [(130, 222), (122, 260), (128, 292)], 24, STONE, 4, 6, 10, 16)}{limb("a", [(272, 224), (286, 260), (274, 293)], 22, STONE, 4, 6, 10, 16)}
{at(368, 168, 6, shaded("head", HEAD, *STONE) + line("M50 7 C36 6 24 8 12 10") + eye(22, -8, 5) + '<ellipse cx="46" cy="-3" rx="2" ry="1.400" fill="#2f2a1e"/>', 1.05)}"""
save(__file__, ART)
