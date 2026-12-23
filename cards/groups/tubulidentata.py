"""Aardvark: arched back, donkey ears, long tube snout and digging claws, with termites on the menu."""
from _mammal import *

SKIN = fur("#c39a80")
BODY = [(104, 206, 28), (142, 184, 44), (198, 172, 46), (250, 178, 37), (282, 184, 26)]
HEAD = "M-22 -20 C-8 -32 14 -28 32 -14 C52 0 80 12 104 26 C108 36 102 44 92 42 C66 36 34 30 6 24 C-20 20 -32 0 -22 -20Z"
ants = "".join(at(x, y, a, '<ellipse rx="4" ry="2.500" fill="#5a2f1c"/><circle cx="5" r="2.200" fill="#5a2f1c"/>') for x, y, a in ((392, 290, 20), (408, 296, -30), (424, 288, 60), (380, 299, 0), (432, 299, 10), (404, 282, -60)))
MOUND = shaded("mound", "M394 350 C396 300 404 262 420 240 C434 230 446 240 452 256 V350Z", "#d08a5c", "#b56c40", "#85492a", '<ellipse cx="424" cy="278" rx="5" ry="7" fill="#6b3820"/><ellipse cx="436" cy="258" rx="4" ry="5" fill="#6b3820"/>')
ART = f"""{ground(**{**SAVANNA, "tufts": ((22, 30, -7), (36, 42, 4), (50, 26, 9))})}{MOUND}
{tailed("tail", [(104, 206, 23), (68, 230, 15), (36, 258, 9), (8, 280, 3)], SKIN)}
{paw("hf", [(146, 212), (172, 244), (160, 286)], 19, far(SKIN), claws="#5d4a3c")}{paw("af", [(264, 200), (286, 236), (290, 284)], 17, far(SKIN), claws="#5d4a3c")}
{trunk("body", BODY, SKIN, "#dfc0a6", line("M168 146 q-10 26 2 52 M226 146 q-8 24 0 48", 3, "#a57c63"))}
{paw("h", [(120, 212), (148, 250), (126, 289)], 26, fur("#94705a"), claws="#5d4a3c")}{paw("a", [(240, 202), (264, 242), (254, 289)], 21, fur("#94705a"), claws="#5d4a3c")}
{at(300, 176, 22, ear("e2", 0, -20, -10, 10, 46, SKIN, "#dba99a", .4) + shaded("head", HEAD, *SKIN) + ear("e", -12, -18, -34, 11, 50, SKIN, "#e7b8a8", .4) + look(24, -8, 4.600, "#2a1c14", "#4a3226") + '<path d="M96 24 C106 22 112 32 108 40 C102 44 94 42 92 36Z" fill="#b07a68"/><ellipse cx="102" cy="31" rx="3" ry="2.200" fill="#4a2c22"/>' + line("M94 40 C78 36 62 33 46 30", 2, "#8a6350") + '<path d="M106 40 C116 44 116 52 126 56" fill="none" stroke="#d9707c" stroke-width="3.500" stroke-linecap="round"/>', 1.0)}{ants}"""
save(__file__, ART)
