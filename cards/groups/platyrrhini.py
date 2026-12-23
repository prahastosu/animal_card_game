"""White-faced capuchin on a branch: black cap, pale face and shoulders, tail curled round the wood."""
from _mammal import *

FUR = ("#6b5a50", "#3f322c", "#261d19")
PALE = fur("#ecd3ae")
BODY = [(168, 214, 38), (190, 178, 40), (212, 142, 32), (224, 116, 22)]
TAIL = [(146, 226, 12), (106, 214, 11), (72, 232, 10), (62, 270, 9), (88, 292, 8), (112, 272, 7), (100, 252, 5)]
BR = "M0 254 C110 240 220 254 320 234 C380 222 420 212 448 204 V234 C400 248 350 260 300 268 C200 282 100 272 0 286Z"
ART = f"""{shaded("br", BR, "#a5814f", "#86643c", "#5f4526", line("M40 264 q80 -8 150 0 M260 260 q70 -8 150 -34", 3, "#6f4f31"))}{leaf(406, 214, -70, 1.1)}{leaf(430, 208, 40, .9)}
{tailed("tail", TAIL, FUR)}
{shaded("fa", tube((234, 140, 12), (282, 160, 8), (312, 142, 6)), *far(PALE))}{hand(314, 140, -30, .7, far(fur("#7a5a48")))}
{shaded("body", tube(*BODY), *FUR, '<path d="M170 90 H270 V150 C250 170 210 172 176 150Z" fill="#ecd3ae"/>')}
{shaded("h2", tube((176, 216, 24), (240, 210, 15), (250, 244, 9)), *far(FUR))}{hand(254, 248, 10, .75, far(fur("#7a5a48")))}
{shaded("h", tube((168, 218, 32), (222, 214, 20), (214, 248, 11)), *FUR)}{hand(220, 252, 10, .85, fur("#7a5a48"))}
{at(334, 128, 0, '<circle r="15" fill="#c9803a"/><path d="M-12 8 A15 15 0 0 0 14 4 A20 20 0 0 1 -12 8Z" fill="#8f5522"/><path d="M0 -14 q4 -8 10 -8" fill="none" stroke="#5a8a38" stroke-width="4"/>')}
{shaded("a", tube((214, 136, 17), (254, 178, 11), (318, 150, 7)), *PALE, '<path d="M236 130 H350 V200 H236Z" fill="#3f322c"/>')}{hand(320, 148, -34, .8, fur("#7a5a48"))}
{at(240, 82, 0, shaded("head", "M-6 -46 C22 -48 42 -28 42 -4 C42 8 50 14 48 24 C44 36 22 40 4 38 C-24 38 -42 20 -42 -4 C-42 -28 -28 -46 -6 -46Z", *PALE, '<path d="M-50 -50 H44 C46 -34 34 -26 20 -22 C4 -26 -8 -18 -14 -4 L-22 6 C-30 0 -40 -10 -50 -6Z" fill="#33251f"/><path d="M14 -10 C28 -18 44 -10 44 4 C52 14 48 30 30 32 C14 32 4 22 6 8Z" fill="#f2bfa6"/>') + ear("e", -24, 10, -70, 9, 13, fur("#e8b59c"), "#c98f7c") + look(18, -2, 4.600, "#6b3f22", "#2a1c14") + look(35, -2, 4.200, "#6b3f22", "#2a1c14") + '<path d="M26 10 q3 5 7 0" fill="none" stroke="#7a4636" stroke-width="2.400" stroke-linecap="round"/>' + line("M16 21 Q28 28 40 20", 2.400, "#7a4636"), 1.08)}"""
save(__file__, ART)
