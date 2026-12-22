"""Freshwater angelfish, a striped sail taller than it is long, slipping between Amazon weeds."""
from _fish import *

PEARL = ("#ffffff", "#e6e6dc", "#b9b9a8")
BODY = "M108 172 C136 132 178 104 226 100 C276 100 318 134 344 172 C350 178 346 186 338 188 C308 224 270 242 226 240 C180 238 136 212 108 180Z"
bars = "".join(f'<path d="{d}" fill="#26262c"/>' for d in ("M196 60 L224 60 C214 120 214 220 226 290 L200 290 C186 220 186 120 196 60Z", "M282 80 L298 80 C292 130 292 200 300 260 L284 260 C276 200 276 130 282 80Z", "M112 120 H128 V220 H112Z"))
ART = f"""{ripples((40, 50), (340, 60))}{bed("#b89f6c", "#8a7448")}{"".join(weed(x, h, c) for x, h, c in ((40, 210, "#6fa35c"), (64, 150, "#8fb85c"), (398, 230, "#6fa35c"), (424, 170, "#8fb85c"), (376, 120, "#8fb85c")))}
{caudal("t", 114, 176, 0, 64, 54, 54, .8, PEARL, 5)}{shaded("d", "M258 108 C240 74 204 36 150 12 C156 56 156 100 164 130Z", *PEARL, line("M240 106 L166 30 M218 108 L160 52 M196 116 L160 80", 2.4, "#b9b9a8") + '<path d="M190 0 H214 C204 50 200 90 204 130 L186 130 C182 90 182 50 190 0Z" fill="#26262c"/>')}{shaded("a", "M262 232 C246 264 206 300 152 322 C160 282 156 240 164 212Z", *PEARL, line("M242 236 L168 304 M220 236 L162 284 M198 230 L160 256", 2.4, "#b9b9a8") + '<path d="M196 210 H216 C208 250 208 290 214 330 L190 330 C184 290 186 250 196 210Z" fill="#26262c"/>')}
{shaded("body", BODY, *PEARL, bars)}<path d="M292 212 C290 244 282 276 262 306 M284 216 C280 246 270 272 250 296" fill="none" stroke="#d9d9cc" stroke-width="4" stroke-linecap="round"/>
{fan("p", 262, 186, 158, 44, 32, PEARL, 4)}{line("M346 180 C338 186 330 188 322 186", 3, "#6b6b60")}{look(308, 160, 10, "#e8502c", "#26262c")}{fish("n", 366, 84, 176, .5, fur("#3fa8dc"))}{fish("n2", 330, 58, 176, .5, fur("#3fa8dc"))}"""
save(__file__, ART)
