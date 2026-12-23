"""Limpets at low tide: each one grinds its own seat in the rock and comes home to it."""
from _soft import *
from _feather import swell

SH = fur("#c9b08a")


def limpet(n, x, y, r, s, tones=SH):
    ribs_ = line(" ".join(f"M-8 -78 L{f * 92:.0f} {14 - 4 * f * f:.0f}" for f in (-1, -.72, -.44, -.16, .14, .42, .7, .98)), 6, tones[2])
    return at(x, y, r, '<ellipse cy="10" rx="92" ry="13" fill="#4a4f56" fill-opacity=".5"/>' + shaded(n, "M-94 8 C-72 -34 -40 -72 -8 -82 C28 -70 66 -30 94 8 C60 22 -60 22 -94 8Z", *tones, ribs_ + line("M-64 -14 C-30 0 32 0 66 -16 M-40 -42 C-20 -32 14 -32 36 -46", 4, tones[0])), s)


ART = f"""{swell(96, "#7fc0d4")}{swell(120, "#9fd4e2", .8)}<path d="M-10 343 V214 C60 176 130 170 200 150 C280 132 360 150 458 128 V343Z" fill="#6f7780"/><path d="M-10 214 C60 176 130 170 200 150 C280 132 360 150 458 128 V146 C360 168 280 150 200 168 C130 188 60 194 -10 232Z" fill="#8f98a1"/>
{line("M276 300 l10 -12 l10 12 l10 -12 l10 12 l10 -12 l10 12 l10 -12 l10 12 M296 324 l10 -12 l10 12 l10 -12 l10 12 l10 -12 l10 12", 5, "#a8b2ba")}{limpet("b", 354, 166, -4, .6, fur("#a8a07c"))}{limpet("c", 66, 212, -20, .5, fur("#b89a7c"))}{limpet("a", 194, 262, -8, 1.35)}{limpet("d", 390, 252, 0, .56)}{line("M40 60 q10 -10 18 0 q10 -10 18 0 M330 44 q8 -8 15 0 q8 -8 15 0", 3.4, "#7f8e99")}"""
save(__file__, ART)
