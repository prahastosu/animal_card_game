"""European rabbit sitting up in a meadow: tall ears, strong back legs, white cotton tail."""
from _mammal import *

FUR = fur("#a98b66")
WHITE = "#fbf3e6"
BODY = [(146, 238, 44), (174, 208, 54), (220, 184, 46), (258, 162, 34)]
HEAD = "M-34 -18 C-26 -40 4 -44 26 -32 C46 -22 60 -6 58 8 C56 20 44 26 30 26 C12 30 -14 30 -28 18 C-38 8 -40 -6 -34 -18Z"
clover = "".join(at(x, 300, 0, line("M0 0 V-26", 2.500, "#4d7a2c") + "".join(at(0, -30, a, '<ellipse cx="6" rx="6" ry="4.500" fill="#5a8a38"/>') for a in (-90, 30, 150))) for x in (344, 366, 392))
ART = f"""{ground(**MEADOW)}{clover}
<path d="{fuzz([(106, 246, 18), (90, 238, 17)], 6)}" fill="{WHITE}"/><circle cx="98" cy="240" r="21" fill="{WHITE}"/><path d="M82 252 a21 21 0 0 0 32 4 a26 26 0 0 1 -32 -4Z" fill="#dccfba"/>
{paw("af", [(270, 196), (292, 232), (298, 285)], 14, far(FUR))}
{trunk("body", BODY, FUR, WHITE, low=1.0)}
{shaded("h", tube((166, 238, 42), (206, 256, 26), (190, 278, 14)), *FUR)}{shaded("hp", "M150 296 C146 282 160 274 186 276 C214 276 240 278 250 288 C252 296 246 298 238 298 H158Z", *FUR)}{line("M232 296 v-7 M242 296 v-6", 2, "#7a6040")}
{paw("a", [(252, 194), (270, 236), (266, 289)], 18, FUR)}
{at(280, 128, 0, ear("e2", 6, -30, 14, 12, 78, far(FUR), PINK, .25) + shaded("head", HEAD, *FUR, f'<path d="M20 6 C34 -4 50 0 62 8 V34 H-10 C4 28 14 18 20 6Z" fill="{WHITE}"/><ellipse cx="18" cy="-11" rx="15" ry="13" fill="{WHITE}"/>') + ear("e", -12, -28, -16, 14, 84, FUR, "#f0b9b2", .25) + look(20, -10, 7.500, "#3a2414", "#2c1c10") + nose(56, 2, 5.500, "#e08a94") + line("M54 8 Q48 16 38 15", 2, "#8a6a48") + whiskers(44, 6, 30, "#6b5238"), 1.08)}"""
save(__file__, ART)
