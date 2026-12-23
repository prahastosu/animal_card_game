"""Pterodaustro: up-curved jaws with a brush of hundreds of fine teeth, straining food from shallow water."""
from _pterosaur import *

BODY = [(120, 186, 7), (150, 176, 20), (190, 156, 25), (224, 130, 17), (238, 98, 11), (254, 72, 10), (276, 64, 10)]
UP = "M-14 -12 C-2 -24 16 -22 28 -14 C52 0 88 10 128 -14 C104 18 60 24 28 16 C14 14 4 14 -4 13 C-16 8 -22 -4 -14 -12Z"
LOW = "M-6 8 C26 24 86 42 138 -8 C120 38 60 50 18 28 C6 22 -4 16 -6 8Z"
bristles = line(" ".join(f"M{x} {24 - (x - 70) ** 2 * .006 + 8:.0f} L{x + 5} {24 - (x - 70) ** 2 * .009 - 12:.0f}" for x in range(28, 124, 4)), 1.7, "#f6f3ea")
ART = f"""<path d="M0 262 Q28 254 56 262 T112 262 T168 262 T224 262 T280 262 T336 262 T392 262 T448 262 V333 H0Z" fill="#dedad2"/>
<path d="M200 220 L70 96 Q74 170 126 204 Q160 224 200 220Z" fill="#8c826c"/>
{limb("hf", [(150, 186), (176, 214), (162, 246), (166, 290)], 11, STONE_FAR, 4, 6, 12, 14, None)}{shaded("af", tube((214, 146, 11), (236, 196, 8), (262, 240, 6), (262, 284, 5)), *STONE_FAR)}
{trunk("body", BODY)}
{limb("h", [(134, 186), (160, 218), (136, 250), (142, 300)], 15, STONE, 4, 6, 14, 14, None)}
{shaded("w", "M230 246 L92 70 Q88 156 144 204 Q186 236 230 246Z", *SKINS, line("M214 238 Q140 184 104 110 M200 234 Q126 182 98 132", 2, "#a39982"))}{shaded("a", tube((200, 148, 14), (214, 204, 10), (230, 244, 8), (230, 298, 6)) + tube((230, 244, 7), (160, 176, 4), (92, 70, 1.500)), *STONE)}
{at(286, 62, 26, shaded("low", LOW, "#a39982", "#8c826c", "#665d4b") + bristles + shaded("head", UP, *STONE) + eye(15, -7, 5) + '<ellipse cx="44" cy="6" rx="4" ry="1.600" fill="#2f2a1e"/>', 1.05)}
<path d="M0 286 Q28 278 56 286 T112 286 T168 286 T224 286 T280 286 T336 286 T392 286 T448 286 V333 H0Z" fill="#c2baab"/><g fill="none" stroke="#f9f8f5" stroke-width="4"><path d="M0 286 Q28 278 56 286 T112 286 T168 286 T224 286 T280 286 T336 286 T392 286 T448 286"/></g>"""
save(__file__, ART)
