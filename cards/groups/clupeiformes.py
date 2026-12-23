"""Sardines packed into a bait ball: hundreds of fish turning as one."""
from _fish import *

BLUE = ("#8fb8d4", "#3f7aa8", "#2b5678")


def sardine(i, x, y, r, s):
    d = "M34 0 C20 -12 -14 -12 -32 0 L-48 -12 C-43 -4 -43 4 -48 12 L-32 0 C-14 12 20 12 34 0Z"
    return at(x, y, r, f'<path d="{d}" fill="#e6eef2"/><path d="M34 0 C20 -12 -14 -12 -32 0 L-48 -12 L-44 -2 C-20 -3 10 -3 34 0Z" fill="{BLUE[1 + i % 2]}"/>' + spots([(8, 0, 2), (-2, 0, 2), (-12, 0, 2)], "#2b4a66") + '<circle cx="23" cy="-1" r="3.4" fill="#fff"/><circle cx="24" cy="-1" r="2" fill="#14202b"/>', s)


school = "".join(sardine(i * 7 + k, round(224 + r * 1.42 * cos(radians(a)), 1), round(166 + r * .86 * sin(radians(a)), 1), round(degrees(atan2(.86 * cos(radians(a)), -1.42 * sin(radians(a)))), 1), .86)
                 for i, (r, n) in enumerate(((140, 14), (110, 11), (78, 8), (44, 5))) for k in range(n) for a in (360 / n * k + i * 13,))
ART = f"""<rect width="448" height="333" fill="#6fb4cc"/><ellipse cx="224" cy="166" rx="196" ry="120" fill="#4f94b0"/><ellipse cx="224" cy="166" rx="130" ry="78" fill="#3f7f9c"/>{school}{sardine(99, 224, 166, -8, 1.1)}"""
save(__file__, ART)
