"""Greater roadrunner flat out across the desert, shaggy crest up, a lizard in its beak."""
from _feather import *

TAN = fur("#b08a5e")
PALE = "#f1e6d0"
STREAK = "#4a3626"
BODY = [(108, 184, 16), (148, 170, 32), (204, 162, 38), (250, 146, 28), (280, 118, 19)]
cactus = at(400, 290, 0, shaded("cac", "M-14 14 V-90 C-14 -112 14 -112 14 -90 V-50 C24 -50 26 -54 26 -66 C26 -76 42 -76 42 -66 C42 -40 32 -32 14 -32 V14Z M-14 -24 C-34 -24 -40 -34 -40 -56 C-40 -66 -26 -66 -26 -56 C-26 -44 -22 -42 -14 -42Z", *fur("#5a9a5c"), line("M-4 -86 V6 M5 -86 V6", 2, "#3d7340")), .95)
ART = f"""{ground(**{**SAND, "tufts": ()})}{cactus}<path d="M58 298 q-18 -14 -40 -3 v6 h48Z M118 298 q-12 -10 -26 0Z" fill="#e8d3a0"/>
{shank("lf", (214, 186), (262, 216), (296, 258), 16, far(TAN), "#8a94a0", 1.300, rot=16)}
{feathers(122, 180, 184, 204, 5, 116, 17, ("#4a3a30", "#5f4c3e"))}{line("M8 176 l6 10 M10 154 l8 8 M18 138 l8 8", 5, "#f7f4ee")}
{shaded("body", tube(*BODY), *TAN, f'<path d="M150 204 C210 206 262 180 300 130 V220 H150Z" fill="{PALE}"/>' + line("M240 130 l-6 14 M254 126 l-6 16 M268 118 l-4 14 M246 154 l-6 14 M262 146 l-4 14 M276 136 l-2 12", 3.400, STREAK))}
{shank("l", (190, 190), (168, 236), (108, 256), 20, TAN, "#a3adb8", 1.300, rot=110)}
{folded("w", 238, 160, 6, 126, 52, TAN, fur("#5a4636"), 5, 2, line("M-24 -10 l-14 4 M-24 6 l-14 4 M-46 -12 l-14 4 M-48 4 l-14 4 M-70 -8 l-12 4", 3.400, PALE))}
{at(300, 96, 2, "".join(plume(-8 - i * 4, -16 + i * 2, 226 - i * 12, 34 - i * 3, 9, (STREAK, "#8a6a48")[i % 2]) for i in range(5)) + line("M66 16 l-13 5 l-3 7 M66 16 l13 5 l2 7 M66 36 l-11 6 l-2 7 M66 36 l11 5 l3 7", 3.4, "#5f7d38") + shaded("liz", tube((66, -4, 5), (66, 6, 4.5), (67, 16, 6.5), (66, 30, 6), (66, 42, 4), (72, 60, 2.2), (64, 76, .8)), *fur("#7a9a4a")) + bill("b", 18, 4, 4, 54, 13, fur("#6b655e"), .5) + shaded("head", "M-26 4 C-28 -18 -6 -26 10 -20 C24 -14 28 0 20 12 C8 22 -22 22 -26 4Z", *TAN, line("M-14 -14 l-4 8 M-4 -18 l-4 8 M-14 6 l-4 8", 3, STREAK)) + '<path d="M-8 -2 L2 -6 L0 4Z" fill="#d9472e"/><path d="M10 -10 L20 -6 L8 -2Z" fill="#4a8fd0"/>' + look(6, -5, 5, "#f0c83c", STREAK))}"""
save(__file__, ART)
