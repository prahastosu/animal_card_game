"""Giant squid lashing a fish with its two long clubs, an eye as big as a dinner plate."""
from _soft import *

RED = fur("#d9503c")
clubs = line("M40 40 C100 20 150 60 196 84 M36 -30 C80 -60 150 -40 190 8", 9, "#b83a2c") + at(196, 70, 60, '<ellipse rx="34" ry="13" fill="#b83a2c"/>' + spots([(x, y, 4) for x in (-20, -7, 6, 19) for y in (-5, 5)], "#ffd9bd")) + at(186, 20, 80, '<ellipse rx="34" ry="13" fill="#b83a2c"/>' + spots([(x, y, 4) for x in (-20, -7, 6, 19) for y in (-5, 5)], "#ffd9bd"))
arms = "".join(arm(26, -26 + i * 8, -.6 + i * .18, [.006 * k, .012 * k, -.02 * k, -.05 * k], 142 - abs(i - 3) * 7, 11, ("#d9503c", "#b83a2c")[i % 2], k) for i in range(8) for k in (1 if i > 3 else -1,))
ART = f"""{deep("#0f2140", "#5a7ab0")}{at(204, 150, 24, f'''{clubs}{arms}<path d="M-206 0 C-190 -50 -140 -66 -112 -44 L-112 44 C-140 66 -190 50 -206 0Z" fill="#e8806c"/>{shaded("body", "M-214 0 C-170 -30 -110 -44 -50 -40 C-40 -40 -34 -36 -28 -32 C0 -40 34 -36 42 -10 V14 C34 38 0 42 -28 34 C-34 38 -40 42 -50 42 C-110 44 -170 30 -214 0Z", *RED, line("M-46 -46 C-34 -20 -34 20 -46 48", 6, "#8f2a20") + spots([(-150, -8, 6), (-120, 10, 7), (-96, -16, 6), (-72, 8, 8), (-126, -20, 4), (-64, -22, 5)], "#a83426"))}<circle cx="4" cy="0" r="21" fill="#fff3d9"/><circle cx="5" cy="0" r="13" fill="#17131c"/><circle cx="0" cy="-5" r="4" fill="#fff"/>''', .82)}
{at(372, 228, 196, shaded("fish", tube((-46, 0, 6), (-14, 0, 17), (22, 0, 17), (44, 2, 9)), *fur("#8fb0c9")) + '<path d="M-42 0 L-68 -18 L-62 0 L-68 18Z" fill="#6f90aa"/><circle cx="30" cy="-4" r="6" fill="#fff"/><circle cx="31" cy="-4" r="3.400" fill="#17131c"/>', .8)}"""
save(__file__, ART)
