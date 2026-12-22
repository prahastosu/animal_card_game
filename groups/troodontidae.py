"""Mei long asleep like a bird: legs folded, tail wrapped around, head tucked by the arm."""
from _card import STONE, ground, save, shaded, tube
from _theropod import CREAM, claw, feathers, fuzz, at, line

TORSO = "M108 238 C104 176 150 128 218 126 C292 124 344 166 346 224 C346 262 304 286 226 286 C152 286 110 272 108 238Z"
TAIL = [(300, 190, 20), (346, 206, 24), (366, 242, 20), (350, 274, 17), (296, 290, 14), (228, 293, 12), (160, 288, 9), (104, 270, 6), (78, 250, 4)]
NECK = [(286, 186, 24), (304, 156, 24), (304, 122, 20), (272, 100, 16), (236, 108, 14), (218, 132, 13)]
HEAD = "M-14 -14 C2 -30 28 -28 42 -18 C58 -12 76 -4 86 4 C89 9 85 14 78 13 C56 15 36 18 16 21 C-6 21 -18 6 -14 -14Z"
leaves = "".join(at(x, y, a, f'<path d="M0 0 C10 -10 26 -10 36 0 C26 10 10 10 0 0Z" fill="{c}"/>{line("M2 0 H30", 1.6, "#857b67")}') for x, y, a, c in (
    (30, 296, -12, "#b3aa99"), (54, 308, 16, "#c2baab"), (380, 306, -20, "#b3aa99"), (402, 292, 24, "#c2baab"), (120, 312, 6, "#b3aa99"), (300, 316, -8, "#c2baab"), (210, 320, 12, "#b3aa99")))
flecks = "".join(line(f"M{x} {y} q-6 7 -14 7", 3, "#776c57") for x, y in ((190, 142), (220, 138), (250, 140), (168, 158), (202, 158), (236, 156), (270, 156), (152, 178), (296, 188), (316, 206)))
ART = f"""{ground(tufts=())}<g>{leaves}</g>
{shaded("torso", TORSO, *STONE, flecks)}
{shaded("foot", tube((262, 262, 17), (300, 272, 9), (330, 282, 6)), *STONE)}
{shaded("tail", fuzz(TAIL[::-1], 4), *STONE, "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#776c57" stroke-width="9"/>' for x, y, dx, dy in ((330, 262, 34, 26), (296, 270, 4, 40), (256, 272, 2, 40), (216, 274, 0, 38), (178, 272, -4, 36), (142, 268, -8, 30), (110, 258, -10, 26))))}
{feathers(82, 252, 150, 236, 7, 40, 9)}
{shaded("neck", fuzz(NECK, 4), *STONE, line("M310 140 C304 112 280 96 244 104", 5, "#776c57"))}
{at(222, 134, 164, shaded("head", HEAD, *STONE, f'<path d="M-20 -40 H90 V-2 C60 -8 20 -10 -20 -2Z" fill="{CREAM}"/>') + line("M14 5 Q26 14 38 4", 3.4, "#4a4336") + '<ellipse cx="78" cy="8" rx="2.200" ry="1.500" fill="#2f2a1e"/>' + line("M80 -2 C60 -4 44 -8 30 -12", 2.2), .98, .98)}
{feathers(262, 196, 96, 186, 12, 100, 17, taper=.3)}{shaded("shoulder", "M238 176 C256 160 290 168 292 192 C292 212 272 220 254 216 C236 212 226 192 238 176Z", *STONE)}{feathers(268, 188, 96, 186, 10, 62, 14, ("#a39982", "#b3a992"))}"""
save(__file__, ART)
