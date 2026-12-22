"""Hippo yawning in a river: a warning, not a sign of sleep."""
from _mammal import *

HIDE = fur("#8f7f88")
ROSE = "#d9a0a2"
IVORY = ("#fffdf4", "#f3ead4", "#cdbf9d")
BODY = [(60, 250, 40), (110, 218, 64), (178, 208, 76), (240, 214, 62)]
wave = lambda y, c, o=0: f'<path d="M-20 {y} ' + " ".join(f"q28 {-8 if (i + o) % 2 else 8} 56 0" for i in range(9)) + f' V340 H-20Z" fill="{c}"/>'
EGRET = '<path d="M-14 0 C-8 -14 10 -16 14 -8 C18 -18 10 -26 18 -34 C24 -38 30 -34 28 -28 C22 -22 28 -12 20 -2 C12 6 -6 6 -24 4Z" fill="#fffdf6"/><path d="M27 -33 L42 -29 L28 -27Z" fill="#e8a23a"/><circle cx="23" cy="-31" r="1.800" fill="#2a2018"/><path d="M0 2 V16 M7 2 V16" stroke="#3a322c" stroke-width="2.200"/>'
ART = f"""{wave(238, "#a9d8dc")}{at(150, 120, 0, EGRET, 1.1)}
{trunk("body", BODY, HIDE, None, line("M118 160 q-12 24 -8 50 M228 158 q12 20 10 44", 3.400, "#6b5c65"))}
{shaded("lower", "M214 200 C240 226 292 236 344 232 C366 230 378 246 368 260 C346 282 268 286 226 266 C204 254 200 220 214 200Z", *HIDE)}
<path d="M222 196 C236 170 262 130 300 96 L330 120 C312 150 306 190 354 236 C312 240 250 232 222 196Z" fill="#b8656c"/><path d="M240 206 C270 194 320 214 338 232 C306 238 264 232 240 206Z" fill="{ROSE}"/>
{curved("k1", [(340, 240, 9), (344, 212, 8), (334, 190, 2)], IVORY)}{curved("k2", [(312, 242, 7), (314, 222, 6), (310, 208, 2)], IVORY)}{fangs([(262, 224, -10), (276, 230, -10)], "#f3ead4", 5)}
{shaded("upper", "M196 190 C184 160 194 124 222 110 C246 96 262 74 282 48 C296 30 326 34 340 54 C352 74 344 100 324 112 C306 122 296 122 286 130 C264 150 250 176 238 200 C224 214 202 208 196 190Z", *HIDE, f'<path d="M352 60 C350 96 316 112 296 118 C276 126 256 154 240 186 L262 220 L360 130Z" fill="{ROSE}"/>' + line("M206 164 q12 -6 24 -2 M212 180 q10 -4 20 0", 2.600, "#6b5c65"))}
{curved("k3", [(326, 104, 8), (336, 122, 7), (334, 136, 2)], IVORY)}{fangs([(268, 148, 10), (258, 164, 10)], "#f3ead4", 5)}
{ear("e2", 226, 112, 8, 8, 16, far(HIDE), ROSE)}{ear("e", 204, 126, -26, 9, 18, HIDE, ROSE)}{at(238, 114, -46, '<ellipse rx="11" ry="9" fill="#a493a0"/>' + look(1, -1, 4.600, "#3a2418", "#5c4e57"))}<ellipse cx="292" cy="42" rx="6" ry="4" fill="#4a3d45" transform="rotate(-40 292 42)"/><ellipse cx="314" cy="38" rx="6" ry="4" fill="#4a3d45" transform="rotate(10 314 38)"/>
{wave(262, "#6fb0bf", 1)}{line("M40 286 h60 M170 296 h70 M320 288 h64 M250 314 h60 M80 316 h40", 3, "#a9d8dc")}"""
save(__file__, ART)
