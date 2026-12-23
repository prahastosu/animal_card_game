"""Greater flamingo feeding with its head upside down, one leg tucked up."""
from _feather import *

ROSE = fur("#f0a0a4")
LEG = "#e2707c"
BODY = [(84, 110, 16), (124, 100, 38), (178, 104, 42), (222, 118, 26)]
NECK = [(212, 120, 22), (258, 116, 12), (282, 72, 10), (312, 58, 9.500), (336, 92, 9), (334, 160, 9), (330, 222, 9.500)]
ART = f"""{line("M178 140 L196 208 L150 214", 7, "#c05a66")}<circle cx="196" cy="208" r="6.500" fill="#c05a66"/><path d="M152 210 L128 204 L132 214 L124 222 L152 220Z" fill="#c05a66"/>
{feathers(96, 106, 146, 186, 6, 58, 17, ("#e88a90", "#f4b4b4"))}
{shaded("body", tube(*BODY), *ROSE)}
{line("M158 138 L166 214 L156 296", 7.500, LEG)}<circle cx="166" cy="214" r="7.500" fill="{LEG}"/>
{shaded("neck", tube(*NECK), *ROSE)}
{folded("w", 210, 108, -8, 140, 62, fur("#f4b0b0"), INKS, 5, 2, '<path d="M-20 14 C-50 26 -80 20 -104 4 L-110 30 H-20Z" fill="#d9505c"/>')}
{at(334, 232, 124, shaded("bill", "M10 -12 C26 -14 40 -8 48 4 C54 14 52 26 44 32 C40 24 34 18 24 14 C16 12 10 12 6 12Z", *fur("#f3c9c0"), '<path d="M40 -14 C34 0 34 10 38 40 H70 V-14Z" fill="#2f2d33"/>') + shaded("head", "M-20 0 C-22 -14 -6 -20 6 -15 C16 -10 18 4 10 13 C0 18 -18 14 -20 0Z", *ROSE) + look(3, -4, 3.800, "#f0c83c", "#a34a54"))}
{swell(274, "#9fd0d8")}{line("M130 288 q28 8 56 0 M300 290 q30 8 60 0 M60 304 h50 M220 312 h70 M380 306 h40", 3, "#d3ecef")}"""
save(__file__, ART)
