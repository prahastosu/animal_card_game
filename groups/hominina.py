"""Early modern human walking with a spear, in hide clothes: upright and long-legged."""
from _mammal import *

SKIN = fur("#a9704a")
HIDE = fur("#c49a64")
HAIR = ("#5a4238", "#33241e", "#1f1512")
BOOT = fur("#7a5434")


def shoe(name, x, y, rot, tones):
    return at(x, y, rot, shaded(name, "M-11 -14 H9 C10 -6 26 -6 32 2 C34 8 30 10 26 10 H-11 C-14 4 -13 -6 -11 -14Z", *tones, line("M-10 -7 L9 -9", 2.400, "#e6cfa6")))


ART = f"""{ground(**SAVANNA)}
{shaded("fa", tube((212, 122, 11), (180, 152, 9), (166, 188, 7)), *far(SKIN))}{hand(165, 194, 100, .62, far(SKIN))}
{shaded("l2", tube((216, 196, 18), (192, 242, 12), (158, 276, 9)), *far(HIDE))}{shoe("s2", 154, 282, 24, far(BOOT))}
{shaded("l1", tube((226, 196, 20), (252, 240, 13), (258, 282, 10)), *HIDE, line("M236 220 l24 -6 M246 250 l22 -4", 2, "#8f6a3c"))}{shoe("s1", 258, 287, 0, BOOT)}
{shaded("coat", "M204 104 C216 96 238 96 246 106 C254 130 252 160 254 188 C260 204 258 214 250 218 L240 210 L230 220 L218 210 L208 218 L198 206 C194 170 194 130 204 104Z", *HIDE, line("M198 176 Q226 184 256 174", 5, "#7a5434") + line("M214 116 v40 M206 192 v12 M224 196 v12 M242 192 v12", 2.400, "#8f6a3c"))}
<path d="M200 106 C210 94 240 92 250 104 C254 114 244 122 226 122 C208 122 196 116 200 106Z" fill="#7a5a40"/><path d="M202 110 l-4 9 l8 -3 l2 10 l7 -8 l5 9 l6 -8 l7 7 l3 -9 l9 4 l-1 -10Z" fill="#7a5a40"/>
{line("M300 296 L290 36", 5, "#8a5f38")}<path d="M282 40 L288 8 L299 39 Q290 45 282 40Z" fill="#7d8288"/><path d="M288 8 L290 42 L299 39Z" fill="#a9afb5"/>{line("M284 44 L298 43 M284 49 L298 48", 3, "#e6cfa6")}
{shaded("a", tube((230, 122, 13), (254, 156, 10), (288, 148, 7.500)), *SKIN)}{at(294, 147, 0, "".join(f'<path d="{tube((-4, -7 + i * 5, 3), (6, -8 + i * 5, 3), (3, -5 + i * 5, 2.400))}" fill="{SKIN[1 + i % 2]}"/>' for i in range(4)))}
{at(232, 66, 0, f'<path d="{tube((-4, 22, 10), (-4, 38, 11))}" fill="{SKIN[2]}"/>' + shaded("face", "M-4 -30 C14 -32 26 -20 26 -6 C28 0 33 6 32 9 C30 11 27 11 27 13 C28 18 26 26 18 29 C8 32 -4 28 -10 20 C-22 10 -26 -24 -4 -30Z", *SKIN) + '<path d="M22 -20 C14 -40 -18 -42 -28 -22 C-36 -4 -32 20 -22 32 C-16 34 -10 28 -9 18 C-4 12 -6 2 -2 -4 C2 -14 10 -20 22 -20Z" fill="#33241e"/><path d="M-6 -34 C-20 -30 -28 -16 -27 0" fill="none" stroke="#5a4238" stroke-width="4" stroke-linecap="round"/><path d="M-6 4 a4 6 0 1 1 1 9Z" fill="#c98a62"/>' + '<ellipse cx="15" cy="-5" rx="3" ry="3.600" fill="#2a1a12"/><circle cx="16" cy="-6.500" r="1" fill="#fff"/>' + line("M8 -13 Q15 -17 22 -13", 2.800, "#33241e") + line("M15 18 Q21 21 26 17", 2.200, "#6e3c24"), 1.0)}"""
save(__file__, ART)
