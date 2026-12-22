"""Male Bornean orangutan: wide cheek pads, shaggy orange arms, sitting with a piece of fruit."""
from _mammal import *

FUR = fur("#c25a24")
SKIN = fur("#6b5048")
hang = lambda pts: "".join(f'<path d="M{x - 7} {y} L{x - 3 + (i % 2) * 5} {y + h} L{x + 8} {y - 2}Z" fill="{FUR[1 + i % 2]}"/>' for i, (x, y, h) in enumerate(pts))
ART = f"""{ground(**FOREST)}{leaf(40, 304, -20, 1.1)}{leaf(384, 300, -160, 1)}
{shaded("body", "M224 118 C290 118 322 170 324 228 C326 272 300 298 224 298 C148 298 122 272 124 228 C126 170 158 118 224 118Z", *FUR, '<path d="M224 166 C254 172 266 214 256 262 C250 284 198 284 192 262 C182 214 194 172 224 166Z" fill="#a34a1c"/>')}
{shaded("l1", tube((160, 262, 30), (118, 252, 22), (138, 288, 14)), *FUR)}{shaded("l2", tube((288, 262, 30), (330, 252, 22), (310, 288, 14)), *FUR)}{hand(148, 294, 10, .95, SKIN)}{hand(300, 294, 170, .95, SKIN)}
{hang([(92 + i * 6, 190 + i * 8, 30) for i in range(7)])}{shaded("a1", tube((158, 152, 30), (100, 212, 24), (76, 286, 14)), *FUR)}{hand(74, 292, 100, .9, SKIN)}
{hang([(330 + i * 7, 208 - i * 5, 32) for i in range(8)])}{shaded("a2", tube((290, 152, 30), (354, 194, 23), (378, 130, 14)), *FUR)}
{at(382, 98, 0, '<circle r="20" fill="#e8a23a"/><path d="M-17 10 A20 20 0 0 0 19 6 A27 27 0 0 1 -17 10Z" fill="#b8741f"/><path d="M0 -18 q2 -8 8 -9" fill="none" stroke="#5a8a38" stroke-width="4"/>')}{hand(380, 124, -92, .95, SKIN)}
{at(224, 104, 0, shaded("hair", "M0 -76 C38 -76 58 -48 58 -8 C58 34 34 64 0 72 C-34 64 -58 34 -58 -8 C-58 -48 -38 -76 0 -76Z", *FUR) + shaded("pads", "M0 -44 C20 -62 58 -48 64 -10 C68 20 50 42 28 40 L0 30 L-28 40 C-50 42 -68 20 -64 -10 C-58 -48 -20 -62 0 -44Z", *SKIN) + shaded("face", "M0 -46 C20 -48 32 -34 30 -16 C28 -6 36 4 36 20 C34 40 18 48 0 48 C-18 48 -34 40 -36 20 C-36 4 -28 -6 -30 -16 C-32 -34 -20 -48 0 -46Z", *fur("#8a685c")) + '<path d="M-24 44 L-16 72 L-6 54 L0 78 L8 54 L18 72 L24 44 Q0 54 -24 44Z" fill="#d8742f"/>' + look(-14, -18, 5, "#7a4322", "#2a1c18") + look(14, -18, 5, "#7a4322", "#2a1c18") + line("M-24 -29 Q-14 -34 -5 -28 M24 -29 Q14 -34 5 -28", 3.500, "#4a332c") + '<path d="M-6 4 q3 5 5 1 M6 4 q-3 5 -5 1" stroke="#33211c" stroke-width="3" fill="none" stroke-linecap="round"/>' + line("M-20 25 Q0 34 20 25", 2.800, "#33211c"), .98)}"""
save(__file__, ART)
