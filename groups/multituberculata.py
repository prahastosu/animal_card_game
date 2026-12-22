"""Taeniolabis: like a beaver-sized rodent, but from a separate line; chisel teeth and a blunt face."""
from _mammal import *

BODY = [(98, 238, 26), (136, 218, 46), (188, 204, 52), (238, 196, 42), (270, 186, 32)]
HEAD = "M-32 -20 C-24 -46 6 -50 28 -40 C48 -32 60 -18 62 -4 C64 8 58 16 48 18 C30 26 6 30 -14 26 C-34 20 -40 0 -32 -20Z"
LOG = '<path d="M330 262 C350 252 420 252 448 258 V296 H336 C322 290 320 270 330 262Z" fill="#8c826c"/><ellipse cx="334" cy="279" rx="11" ry="18" fill="#cfc8ba"/><ellipse cx="334" cy="279" rx="5" ry="9" fill="none" stroke="#8c826c" stroke-width="2"/><path d="M364 268 H420 M380 284 H440" stroke="#665d4b" stroke-width="2.500"/>'
ART = f"""{ground()}{LOG}
{tailed("tail", [(96, 252, 12), (62, 272, 9), (32, 274, 6), (10, 262, 3)], STONE, rings([(96, 252, 12), (62, 272, 9), (32, 274, 6), (10, 262, 3)], 3, 1, MARK))}
{paw("hf", [(150, 244), (178, 264), (172, 287)], 18, STONE_FAR, size=1.3)}{paw("af", [(260, 214), (296, 230), (326, 252)], 15, STONE_FAR)}
{trunk("body", BODY, low=1.0)}
{paw("h", [(130, 236), (160, 264), (138, 289)], 28, STONE, size=1.2)}{paw("a", [(238, 214), (272, 246), (264, 288)], 21, STONE)}
{at(292, 170, 6, ear("e2", 6, -36, 8, 11, 18) + shaded("head", HEAD, *STONE, '<path d="M8 0 C20 -8 46 -6 58 4 C54 20 30 26 12 22Z" fill="#d6cdb9"/>') + ear("e", -14, -30, -22, 13, 22) + eye(24, -18, 6.400) + nose(60, -10, 6) + '<path d="M50 9 L60 5 L61 22 Q56 27 51 23Z" fill="#f6f3ea" stroke="#b9ae97" stroke-width="1.200"/>' + line("M55.500 8 L56 24", 1.200, "#b9ae97") + line("M61 4 C50 12 38 16 26 14", 2.6) + whiskers(48, 2, 28, DARK), 1.12)}"""
save(__file__, ART)
