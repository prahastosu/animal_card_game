"""Ichthyornis skimming the sea like a tern: long narrow wings, toothed beak, dark cap, webbed feet."""
from _bird import *

BODY = [(120, 184, 5), (158, 178, 15), (206, 172, 25), (254, 166, 22), (288, 156, 15)]
HEAD = "M-20 -10 C-14 -30 10 -34 28 -22 C44 -16 70 -8 92 2 C96 6 94 9 88 9 C64 9 42 14 22 18 C-4 22 -24 10 -20 -10Z"
FISH = "M-26 0 C-12 -12 12 -12 24 0 L36 -10 C32 -4 32 4 36 10 L24 0 C12 12 -12 12 -26 0Z"
ART = f"""<path d="M0 270 Q28 258 56 270 T112 270 T168 270 T224 270 T280 270 T336 270 T392 270 T448 270 V333 H0Z" fill="#cfcbc3"/><path d="M0 270 Q28 258 56 270 T112 270 T168 270 T224 270 T280 270 T336 270 T392 270 T448 270" fill="none" stroke="#f9f8f5" stroke-width="5"/><path d="M60 304 q14 -9 28 0 t28 0 M250 310 q14 -9 28 0 t28 0" fill="none" stroke="#f9f8f5" stroke-width="3" stroke-linecap="round"/>
{wing("wf", [(238, 158, 9), (268, 116, 7), (336, 76, 5), (408, 60, 2)], (92, 20), (44, 34), 17, 12, FAR_FEATHERS, FAR_FEATHERS, STONE_FAR)}
{feathers(130, 182, 168, 200, 6, 72, 11)}
<path d="{tube((166, 188, 7), (142, 200, 3.5), (118, 200, 3))}" fill="{DARK}"/><path d="M120 196 L92 194 L98 201 L92 208 L120 204Z" fill="{DARK}"/>
{shaded("body", tube(*BODY), *STONE, f'<path d="{tube((130, 196, 6), (200, 192, 16), (262, 184, 15), (300, 170, 8))}" fill="{CREAM}"/>')}
{at(294, 148, 10, shaded("jaw", "M4 16 C30 15 60 14 84 16 C84 22 70 23 56 24 C38 27 20 27 4 23Z", "#857b67", "#665d4b", "#5f5747") + shaded("head", HEAD, *STONE, '<path d="M-28 -34 H36 C40 -20 44 -14 52 -10 C30 -10 0 -12 -26 0Z" fill="#5f5747"/><path d="M34 -24 C40 -6 40 4 34 20 H100 V-10Z" fill="#776c57"/>') + teeth(80, 9, 36, 14, 9, 6) + line("M88 8 C64 9 46 12 30 15", 2.2, "#4a4336") + eye(16, -5, 5.6, False) + '<ellipse cx="52" cy="-5" rx="3" ry="1.300" fill="#2f2a1e"/>')}
{wing("w", [(222, 162, 12), (194, 112, 9), (120, 74, 6), (56, 70, 2)], (108, 168), (64, 48), 20, 14)}
{at(386, 262, -52, shaded("fish", FISH, "#d9d4ca", "#b7ad9b", "#8c826c") + '<circle cx="17" cy="0" r="0" />')}<path d="M362 276 q12 -10 24 -4 q14 -8 26 4Z" fill="#f9f8f5"/>"""
save(__file__, ART)
