"""Cobra rearing up: spread hood seen from the front, pale belly scales with two dark bars, small smooth head."""
from _reptile import *

SKIN = ("#b98a54", "#94683a", "#614324")
C1 = [(66, 270, 11), (110, 282, 19), (180, 288, 23), (262, 288, 23), (334, 278, 20), (374, 256, 13)]
C2 = [(116, 248, 15), (160, 258, 20), (224, 262, 22), (286, 256, 20), (322, 242, 15)]
TAIL = [(368, 268, 12), (398, 262, 9), (414, 238, 6), (402, 216, 3)]
HOOD = "M224 58 C252 60 276 84 284 118 C290 150 272 178 254 200 C246 214 246 232 248 256 H200 C202 232 202 214 194 200 C176 178 158 150 164 118 C172 84 196 60 224 58Z"
BELLY = "M224 78 C244 82 250 104 248 130 C246 160 240 180 240 206 C240 226 241 240 242 256 H206 C207 240 208 226 208 206 C208 180 202 160 200 130 C198 104 204 82 224 78Z"
scutes = "".join(f"M196 {y} Q224 {y + 7} 252 {y} " for y in range(92, 256, 11))
ART = f"""{ground(**FOREST)}
{shaded("tail", tube(*TAIL), *SKIN)}{shaded("c2", tube(*C2), *SKIN, rings(C2, 6, 2, "#7a532c", 2, None, 1, -.3) + stripe(C2, -.8, 6, "#ecd6a4"))}
{shaded("hood", HOOD, *SKIN, '<path d="M224 66 C260 74 280 110 274 140 C268 166 250 182 240 206 H208 C198 182 180 166 174 140 C168 110 188 74 224 66Z" fill="#a97a46"/>' + f'<clipPath id="b"><path d="{BELLY}"/></clipPath><path d="{BELLY}" fill="#f0dcae"/><g clip-path="url(#b)"><path d="M190 132 H260 V148 H190Z M190 166 H260 V178 H190Z" fill="#5a3d22"/>{line(scutes, 2, "#cfae72")}</g>' + '<path d="M184 112 a8 11 0 1 0 1 0Z M264 112 a8 11 0 1 0 1 0Z" fill="#5a3d22"/>')}
{shaded("c1", tube(*C1), *SKIN, rings(C1, 6, 2, "#7a532c", 2, None, 1, -.3) + stripe(C1, -.8, 7, "#ecd6a4"))}
{at(224, 62, 0, line("M0 26 V44 M0 44 C-2 50 -5 54 -9 58 M0 44 C2 50 5 54 9 58", 2.8, "#2b2326") + shaded("head", "M0 -30 C18 -30 30 -18 30 -2 C30 14 18 28 0 28 C-18 28 -30 14 -30 -2 C-30 -18 -18 -30 0 -30Z", *SKIN, '<path d="M-24 14 C-10 8 10 8 24 14 L16 32 H-16Z" fill="#f0dcae"/>' + line("M0 -30 V-6 M-12 -26 C-12 -16 -8 -8 0 -6 C8 -8 12 -16 12 -26", 2, "#7a532c")) + line("M-17 14 Q0 22 17 14", 2.4, "#4a321a") + look(19, -2, 4.8, "#d98a2c", "#33220f") + '<g transform="scale(-1 1)">' + look(19, -2, 4.8, "#d98a2c", "#33220f") + '</g><circle cx="-5" cy="7" r="1.600" fill="#33220f"/><circle cx="5" cy="7" r="1.600" fill="#33220f"/>', 1.05)}"""
save(__file__, ART)
