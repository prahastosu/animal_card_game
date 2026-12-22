"""Horsehair worm: it steered this cricket to the water, and now it leaves to join the knot."""
from _soft import *

DK = "#4a2f1c"
knot = " ".join(f"{'M' if i == 0 else 'L'}{318 + (58 + 20 * sin(t * .37)) * cos(t * 1.0) + 22 * sin(t * 2.3):.0f} {246 + (32 + 10 * cos(t * .53)) * sin(t * 1.31) + 12 * cos(t * 2.1):.0f}" for i in range(230) for t in (i * .17,))
CR = fur("#7a4f2c")
ART = f"""{water("#dcecf0")}<path d="M-10 170 C60 150 130 150 176 176 C200 196 196 230 160 250 C120 276 60 290 -10 300Z" fill="#7fa95a"/><path d="M160 182 C250 160 360 166 458 158 V343 H-10 V296 C70 288 130 270 166 246 C196 226 196 204 160 182Z" fill="#7fbccb"/><path d="M-10 296 C70 288 130 270 166 246 C196 226 196 204 160 182 L176 176 C214 204 208 234 174 256 C136 282 70 300 -10 310Z" fill="#a88a5c"/>
{line("M20 172 C24 130 16 90 30 50 M40 166 C48 130 50 110 66 84 M412 200 C408 140 420 90 410 40 M432 210 C436 160 430 130 442 90", 7, "#5f8f3c")}<g fill="none" stroke="#a9d6e0" stroke-width="4"><ellipse cx="316" cy="248" rx="112" ry="62"/></g>
{line(knot, 5.5, DK)}{line("M160 188 C196 176 214 214 240 206 C264 198 262 226 284 236", 5.5, DK)}
{at(108, 172, 12, line("M14 6 L30 -52 L56 34 L70 36", 9, "#5f3a1c") + line("M-24 14 L-36 34 L-46 36 M-6 16 L-10 36 L-20 40", 6, "#5f3a1c") + shaded("cr", tube((-56, -2, 14), (-34, -2, 18), (0, 0, 18), (36, 4, 14), (54, 6, 7)), *CR, line("M-26 -24 C-16 -8 -16 8 -26 24", 4, "#4f3018")) + '<path d="M-24 -16 C6 -26 40 -14 58 4 C30 4 0 2 -24 -4Z" fill="#a8743c"/>' + line("M-62 -12 C-80 -40 -70 -60 -50 -70 M-66 -10 C-92 -30 -96 -50 -88 -66", 3, "#5f3a1c") + facet(-60, -6, 5, 7, "#241a18"))}"""
save(__file__, ART)
