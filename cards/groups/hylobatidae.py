"""Gibbon hanging from a branch by two very long arms, short legs tucked up, pale face ring, no tail."""
from _mammal import *

FUR = fur("#c98f4e")
DARKS = fur("#4a3a34")
BR = "M0 30 C110 44 220 24 320 34 C380 40 420 34 448 28 V54 C400 62 350 64 300 60 C200 54 100 70 0 58Z"
grip = lambda x: "".join(f'<path d="{tube((x + i * 8, 62, 4.500), (x - 2 + i * 8, 40, 4.500), (x + 5 + i * 8, 26, 4))}" fill="{DARKS[1 + i % 2]}"/>' for i in range(4))
SOLE = "M-9 -10 C0 -14 8 -10 16 -6 C28 -5 40 -4 44 1 C46 7 40 10 30 9 H-4 C-13 8 -14 -4 -9 -10Z"
sole = lambda n, x, y, rot, tones: at(x, y, rot, shaded(n, SOLE, *tones, line("M32 0 V8 M38 1 V8", 1.800, "#2b211f")) + f'<path d="{tube((14, 4, 5), (20, 14, 4), (28, 18, 3.500))}" fill="{tones[2]}"/>')
ART = f"""{shaded("br", BR, "#a5814f", "#86643c", "#5f4526", line("M40 42 q80 8 150 -4 M260 48 q70 6 150 -4", 3, "#6f4f31"))}{leaf(50, 56, 70, 1.1)}{leaf(76, 36, -80, .9)}{leaf(384, 58, 80, 1.1)}{leaf(410, 34, -60, 1)}
{shaded("a2", tube((250, 170, 17), (310, 124, 11), (330, 62, 8)), *far(FUR))}{grip(318)}
{shaded("l2", tube((232, 254, 19), (292, 246, 12), (282, 286, 8)), *far(FUR))}{sole("s2", 286, 294, 8, far(DARKS))}
{shaded("body", tube((206, 256, 27), (210, 222, 34), (218, 184, 36), (224, 160, 28)), *FUR, '<path d="M232 170 C250 200 246 240 228 280 H280 V160Z" fill="#e3b67c"/>')}
{shaded("l1", tube((206, 258, 25), (260, 262, 15), (240, 298, 9)), *FUR)}{sole("s1", 244, 306, 8, DARKS)}
{shaded("a1", tube((200, 172, 21), (142, 126, 13), (130, 62, 9)), *FUR)}{grip(118)}
{at(232, 142, 0, shaded("head", "M-2 -44 C26 -46 46 -26 46 -2 C50 10 50 24 38 32 C20 42 -10 40 -26 26 C-42 10 -42 -16 -28 -32 C-20 -40 -12 -44 -2 -44Z", *FUR, '<path d="M6 -24 C24 -32 46 -20 46 0 C52 14 48 28 32 32 C12 34 -4 18 -4 0 C-4 -10 -2 -20 6 -24Z" fill="#fbeedb"/><path d="M10 -14 C24 -20 42 -12 42 2 C46 14 42 24 30 26 C14 26 6 14 6 0 C6 -6 6 -12 10 -14Z" fill="#5a4640"/>') + look(17, -3, 4.600, "#a8642a", "#1f1512") + look(34, -3, 4.200, "#a8642a", "#1f1512") + '<path d="M24 8 q3 4 7 0" fill="none" stroke="#1f1512" stroke-width="2.400"/>' + line("M16 17 Q27 23 38 16", 2.400, "#1f1512"), 1.04)}"""
save(__file__, ART)
