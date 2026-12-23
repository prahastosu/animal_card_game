"""Mei long asleep: curled up nose to tail, wing folded, tail wrapped around the front."""
from _card import STONE, ground, save, shaded, tube
from _theropod import CREAM, at, bands, claw, feathers, fuzz, line

BACK = [(92, 262, 5), (116, 246, 36), (164, 216, 56), (218, 204, 66), (270, 206, 56), (306, 214, 40)]
TAIL = [(330, 300, 5), (280, 302, 9), (220, 302, 13), (156, 298, 17), (116, 284, 20), (100, 258, 20), (112, 236, 5)]
NECK = [(296, 196, 34), (334, 206, 25), (356, 236, 19), (344, 262, 17)]
HEAD = "M-22 -8 C-20 -26 2 -32 24 -26 C44 -22 66 -8 84 0 C90 5 88 11 80 12 C56 16 28 18 4 18 C-14 16 -24 6 -22 -8Z"
leaves = "".join(at(x, y, a, f'<path d="M0 0 C10 -10 26 -10 36 0 C26 10 10 10 0 0Z" fill="{c}"/>{line("M2 0 H30", 1.6, "#857b67")}') for x, y, a, c in (
    (24, 304, -12, "#b3aa99"), (52, 318, 16, "#c2baab"), (396, 300, -20, "#b3aa99"), (376, 320, 14, "#c2baab"), (190, 326, 4, "#c2baab")))
ART = f"""{ground(tufts=())}{leaves}
{shaded("back", fuzz(BACK, 6), *STONE, bands([(150, 164, 30, 7), (180, 146, 34, 8), (212, 138, 36, 8), (244, 142, 34, 8), (274, 152, 28, 7)]))}
{shaded("thigh", "M128 270 C120 232 146 206 178 212 C208 218 214 252 194 282 C172 296 140 294 128 270Z", *STONE)}
{shaded("neck", fuzz(NECK, 4), *STONE)}
{feathers(284, 206, 176, 130, 8, 118, 17, taper=.35)}{feathers(286, 206, 178, 128, 7, 72, 14, ("#a39982", "#b3a992"), taper=.25)}{shaded("shoulder", tube((288, 200, 18), (270, 210, 15), (252, 214, 9)), *STONE)}
{feathers(322, 300, -24, 24, 7, 50, 11)}
{shaded("tail", fuzz(TAIL, 4), *STONE, "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#776c57" stroke-width="10"/>' for x, y, dx, dy in ((98, 306, 26, -32), (150, 276, -8, 44), (190, 278, -4, 44), (230, 280, 0, 40), (268, 284, 0, 36), (302, 286, 0, 30))))}
{at(334, 266, -4, shaded("head", HEAD, *STONE, f'<path d="M-30 4 C10 0 50 4 90 8 V30 H-30Z" fill="{CREAM}"/>') + line("M82 9 C62 11 44 11 28 8") + line("M12 -9 Q22 0 34 -8", 3.6, "#4a4336") + '<ellipse cx="78" cy="2" rx="2.200" ry="1.500" fill="#2f2a1e"/>', -1.08, 1.08)}"""
save(__file__, ART)
