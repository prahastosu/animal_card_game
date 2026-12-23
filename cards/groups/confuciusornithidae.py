"""Confuciusornis perched: stout toothless beak, wing claws, two ribbon tail feathers longer than the body."""
from _bird import *

BODY = [(166, 214, 10), (186, 188, 28), (212, 152, 36), (234, 114, 24), (246, 84, 21)]
HEAD = "M-22 -12 C-16 -34 10 -40 28 -26 C36 -20 42 -12 58 -4 C66 0 66 6 58 8 C44 12 32 18 16 22 C-6 24 -26 10 -22 -12Z"


def ribbon(x, y, dx):
    end = f"{x + dx} {y + 96}"
    return f'<path d="M{x} {y} C{x - 14} {y + 40} {x + dx + 12} {y + 60} {end}" fill="none" stroke="#776c57" stroke-width="7" stroke-linecap="round"/>' + at(x + dx, y + 94, 102, '<path d="M-20 -4 C0 -14 26 -12 32 0 C26 12 0 14 -20 4Z" fill="#665d4b"/><path d="M-20 0 H26" stroke="#a39982" stroke-width="2"/>', .8)


ART = f"""{ribbon(160, 196, -58)}{ribbon(168, 200, -26)}
<path d="M0 262 C90 246 190 248 262 240 C330 232 390 214 448 196 V214 C390 234 330 252 262 260 C190 268 90 268 0 284Z" fill="#a69e8d"/><path d="M0 262 C90 246 190 248 262 240 C330 232 390 214 448 196 V203 C390 222 330 240 262 247 C190 255 90 254 0 270Z" fill="#c2baab"/>
{at(352, 226, -64, '<path d="M0 0 C14 -16 38 -16 52 0 C38 16 14 16 0 0Z" fill="#b3aa99"/><path d="M0 0 H44" stroke="#857b67" stroke-width="2"/>')}{at(388, 214, 48, '<path d="M0 0 C14 -16 38 -16 52 0 C38 16 14 16 0 0Z" fill="#b3aa99"/><path d="M0 0 H44" stroke="#857b67" stroke-width="2"/>')}
<path d="{tube((196, 214, 11), (208, 234, 5), (206, 246, 4))}" fill="{STONE[2]}"/><path d="{tube((222, 200, 11), (236, 228, 5), (234, 242, 4))}" fill="{STONE[2]}"/>{perch(206, 249, 1.1)}{perch(235, 246, 1.1)}
{shaded("body", fuzz(BODY, 5), *STONE, f'<path d="{tube((206, 226, 12), (236, 180, 18), (254, 130, 14), (262, 100, 8))}" fill="{CREAM}"/>')}
{at(250, 72, 2, feathers(-8, -14, 172, 230, 6, 26, 7) + shaded("head", HEAD, *STONE, '<path d="M34 -30 C40 -12 40 6 32 26 H76 V-24Z" fill="#5f5747"/>') + line("M58 6 C46 4 38 6 30 9", 2.4, "#4a4336") + eye(16, -10, 6.5) + '<ellipse cx="46" cy="-3" rx="2.200" ry="1.300" fill="#c2b9a4"/>', 1.15)}
{feathers(210, 142, 108, 134, 9, 100, 14, taper=.2)}{feathers(210, 142, 102, 138, 7, 62, 15, ("#a39982", "#b3a992"))}
{shaded("shoulder", tube((204, 158, 15), (218, 136, 19), (236, 156, 11)), *STONE)}{claw(238, 160, 30, 15, 3.5)}{claw(234, 166, 58, 14, 3.5)}"""
save(__file__, ART)
