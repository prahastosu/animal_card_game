"""Priapulid bursting out of the mud, its spiny throat turned inside out to seize a worm."""
from _soft import *

PINK = fur("#e08a7c")
P = [(150, 330, 26), (160, 276, 34), (186, 220, 35), (214, 172, 29), (226, 146, 25)]
hooks = "".join(line(" ".join(f"M{f * w:.0f} {y + 6 * abs(f):.0f} l{f * 13:.0f} {10 if y > -30 else -10}" for f in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)), 4, "#6f2f2a") for y, w in ((6, 36), (-14, 42), (-34, 42), (-54, 33)))
top = "M0 252 C100 240 200 256 300 246 C360 242 410 248 448 250"
ART = f"""{water("#7fb8bf", "#6fa8b0")}{ripples((40, 40), (340, 44))}{weed(410, 120, base=256)}
{shaded("body", tube(*P), *PINK, rings(P, 3, 1, "#b85f54", 2, 50))}{at(238, 110, 22, shaded("head", "M-34 22 C-50 0 -48 -44 -24 -62 C-10 -68 10 -68 24 -62 C48 -44 50 0 34 22 C14 32 -14 32 -34 22Z", *fur("#c9605c"), hooks) + '<ellipse cy="-62" rx="22" ry="8" fill="#4f1f24"/>' + line("M-20 -62 l-6 -14 M-8 -68 l-3 -14 M8 -68 l3 -14 M20 -62 l6 -14", 4, "#6f2f2a"))}
{shaded("prey", tube((266, 58, 7), (290, 34, 10), (326, 44, 11), (350, 76, 10), (384, 72, 5)), *fur("#8fae4c"), rings([(266, 58, 7), (290, 34, 10), (326, 44, 11), (350, 76, 10), (384, 72, 5)], 5, 1, "#5f7f2c", 4, 40))}
<path d="{top} V333 H0Z" fill="#8a7a5c"/><path d="{top} V264 C410 262 360 256 300 260 C200 270 100 254 0 266Z" fill="#b8a67c"/><path d="M84 256 C110 228 128 240 146 262 C166 272 190 266 206 244 C226 234 240 246 252 252 C220 280 120 284 84 256Z" fill="#b8a67c"/><g fill="#b8a67c"><circle cx="96" cy="216" r="6"/><circle cx="116" cy="196" r="4"/><circle cx="256" cy="226" r="5"/><circle cx="274" cy="208" r="4"/></g>
{at(376, 296, -10, line("M-34 8 L-46 16 M34 8 L46 14", 3, "#6f6248") + shaded("dragon", "M-36 0 C-30 -14 20 -16 36 0 C20 16 -30 14 -36 0Z", *fur("#d9b48c"), line("M-20 -16 v32 M-6 -16 v32 M8 -16 v32 M22 -16 v32", 3, "#8f6a44")))}"""
save(__file__, ART)
