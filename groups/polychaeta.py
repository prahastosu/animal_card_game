"""Bobbit worm erupting from the sand to snap a fish in half."""
from _soft import *

IRI = ("#ffb08c", "#8a3f5c", "#4f2040")
P = [(196, 330, 27), (190, 280, 28), (204, 226, 28), (214, 172, 27), (212, 138, 24)]
s = smooth(P)
bristles = line(" ".join(f"M{x + k * nx * r:.0f} {y + k * ny * r:.0f} l{k * nx * 17:.0f} {k * ny * 17 - 7:.0f}" for x, y, r, nx, ny in s[4:38:3] for k in (1, -1)), 6, "#e8a05c")
ART = f"""{water("#6fb8cc", "#5fa8bd")}{ripples((40, 60), (340, 50))}{coral(410, 306, 1.3, "#e88ab0")}{coral(40, 306, 1, "#f0b04c")}{bed()}{bristles}{shaded("body", tube(*P), *IRI, rings(P, 3, 1, "#c9608c", 2, 42) + rings(P, 6, 1, "#6fd0c9", 4, 42))}
{at(222, 76, -10, shaded("fish", "M96 0 C56 -44 -26 -44 -72 -4 L-116 -38 C-106 -12 -106 12 -116 36 L-72 6 C-26 42 56 42 96 0Z", *fur("#f7c93c"), line("M50 -40 C40 -14 40 14 50 40", 4, "#b8901c") + line("M0 -40 q10 38 0 78 M-34 -34 q10 32 0 66", 12, "#3f6fc0")) + '<circle cx="68" cy="-8" r="7" fill="#fff"/><circle cx="70" cy="-7" r="4" fill="#17131c"/>' + line("M92 4 q-8 4 -14 2", 3, "#b8901c"))}
{line("M196 132 C176 118 160 118 142 126 M202 124 C190 108 176 100 160 98 M228 124 C240 108 256 100 272 98 M232 132 C252 118 268 120 286 128", 7, "#f7d9b0")}{shaded("j1", "M204 140 C172 128 158 92 186 58 C190 66 188 74 194 80 C190 88 194 94 200 100 C198 110 206 120 216 128Z", *fur("#5f3a2c"))}{shaded("j2", "M222 140 C254 128 270 92 246 56 C240 64 242 74 236 80 C240 88 234 94 230 100 C232 110 222 120 212 128Z", *fur("#5f3a2c"))}
<path d="M120 304 C140 284 170 292 196 290 C226 292 256 284 278 304 V343 H120Z" fill="#cfb27a"/><path d="M112 306 C140 284 170 292 196 290 C226 292 256 284 286 306 C250 298 150 298 112 306Z" fill="#ead9a8"/><g fill="#ead9a8"><circle cx="116" cy="268" r="5"/><circle cx="134" cy="248" r="4"/><circle cx="272" cy="262" r="5"/><circle cx="292" cy="280" r="4"/><circle cx="258" cy="240" r="3"/></g>"""
save(__file__, ART)
