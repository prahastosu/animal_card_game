"""Warthog kneeling on its wrists to graze, thin tail straight up like an antenna."""
from _mammal import *

HIDE = fur("#8e7a6c")
MANE = "#4a3226"
IVORY = ("#fffdf4", "#f3ead4", "#cdbf9d")
BODY = [(92, 178, 34), (140, 172, 46), (198, 190, 45), (246, 212, 38), (276, 222, 32)]
ART = f"""{ground(**SAVANNA)}
{line("M74 152 C64 126 66 106 60 78", 6, "#6f5e53")}<path d="M56 84 C48 66 54 52 64 44 C72 58 72 72 65 85Z" fill="{MANE}"/>
{hoof("hf", [(126, 190), (152, 224), (134, 254), (142, 286)], 24, far(HIDE), colour="#33261e")}{shaded("af", tube((270, 228, 18), (296, 276, 11), (252, 290, 7)), *far(HIDE))}
{crest(BODY, lambda t: 16 + 16 * t, 6, MANE, 10, None, 1, -44)}{trunk("body", BODY, HIDE, "#a5917f", low=1.0)}
{hoof("h", [(102, 188), (134, 228), (108, 258), (116, 288)], 37, HIDE, colour="#33261e")}{shaded("a", tube((238, 224, 26), (272, 276, 14), (222, 288, 9)), *HIDE)}<path d="M206 282 L224 280 L226 297 H206Z" fill="#33261e"/><ellipse cx="276" cy="284" rx="11" ry="7" fill="#6b5a4e"/>
{at(318, 222, 20, ear("e2", -14, -28, 14, 9, 22, far(HIDE), "#b08a7a", .5) + curved("t2", [(64, 10, 6), (84, 0, 5), (88, -20, 3.500), (78, -32, 1)], far(IVORY)) + shaded("head", "M-40 -14 C-34 -40 -8 -42 10 -30 C30 -22 58 -18 80 -14 C92 -12 96 0 94 14 C92 24 84 24 76 22 C50 28 20 34 -6 32 C-32 30 -46 8 -40 -14Z", *HIDE, '<path d="M82 -22 C78 -4 80 12 84 32 H110 V-22Z" fill="#a98b7c"/>') + '<path d="M18 4 C10 10 12 24 22 28 C30 24 30 12 26 4Z" fill="#6f5e53"/><path d="M44 -20 C46 -30 58 -30 60 -18Z" fill="#7a685b"/>' + curved("t1", [(58, 16, 8), (80, 16, 7), (92, -4, 5), (86, -26, 3), (76, -36, 1)], IVORY) + ear("e", -28, -24, -20, 10, 25, HIDE, "#c49a88", .5) + look(10, -20, 4.400, "#5a3418", "#4a3c33") + '<ellipse cx="88" cy="-2" rx="3" ry="4.500" fill="#33241d"/>' + line("M80 22 C70 22 62 20 54 16", 2.400, "#4a3c33"), 1.0)}"""
save(__file__, ART)
