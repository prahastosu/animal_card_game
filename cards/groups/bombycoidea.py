"""Atlas moth, wider than a dinner plate, with a snake's head on each wingtip and no mouth at all."""
from _bug import *

FORE = "M10 -40 C40 -92 110 -132 176 -128 C200 -126 206 -106 194 -92 C182 -80 176 -62 172 -44 C160 -10 90 0 12 -4Z"
HIND = "M8 -12 C60 -12 116 -8 140 18 C146 50 120 100 84 112 C50 110 22 60 8 20Z"
half = f'''{shaded("hind", HIND, *fur("#c9562c"), line("M10 40 C40 60 100 50 150 6", 7, "#f7e3c4") + line("M30 92 C70 110 120 70 142 30", 9, "#e8a84c"))}<path d="M62 12 L88 8 L80 32Z" fill="#f7ecd3" stroke="#6b2414" stroke-width="4"/>{line("M44 82 l6 -4 M58 92 l6 -5 M76 96 l5 -7 M94 90 l4 -8 M110 76 l3 -9 M122 58 l2 -9", 5, "#6b2414")}
{shaded("fore", FORE, *fur("#d9683c"), line("M34 -74 C60 -56 70 -30 64 0", 7, "#f7e3c4") + line("M116 -128 C128 -90 128 -40 108 4", 6, "#f7e3c4") + '<path d="M156 -140 C160 -110 150 -60 140 10 L200 10 V-140Z" fill="#e8a84c"/>')}<path d="M80 -62 L108 -70 L98 -38Z" fill="#f7ecd3" stroke="#6b2414" stroke-width="4"/><circle cx="182" cy="-108" r="6" fill="#241414"/><path d="M160 -118 q14 -8 26 -6" stroke="#e0503c" stroke-width="5" fill="none" stroke-linecap="round"/>{line("M6 -62 C14 -84 26 -92 42 -98", 4, "#c9974c") + line("M14 -78 l-6 -6 M14 -78 l12 2 M22 -88 l-4 -9 M22 -88 l12 4 M32 -94 l-1 -9 M32 -94 l9 7", 3, "#c9974c")}'''
P = [(0, -44, 15), (0, -10, 15), (0, 24, 14), (0, 54, 7)]
ART = f"""<rect width="448" height="333" fill="#2c4a44"/>{leaf(20, 40, 30, 2.4, "#3f6b54", "#2c5442")}{leaf(420, 40, 120, 2.4, "#3f6b54", "#2c5442")}{leaf(60, 310, -20, 2.2, "#3f6b54", "#2c5442")}{leaf(420, 320, -150, 2.2, "#3f6b54", "#2c5442")}{at(224, 172, 0, f'''{flip(half)}{shaded("body", tube(*P), *fur("#c9562c"), line("M-20 -16 h40 M-20 6 q20 8 40 0 M-20 20 q20 8 40 0 M-20 34 q20 8 40 0", 5, "#f7e3c4"))}{oval("head", 0, -58, 10, 9, fur("#a8401c"))}''', 1.02)}"""
save(__file__, ART)
