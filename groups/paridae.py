"""Great tit hanging upside down from a twig to reach the seeds."""
from _feather import *

YEL = fur("#f5d03c")
ART = f"""{line("M-10 54 C100 30 260 40 460 26", 11, "#86643c")}{line("M300 34 C330 60 340 90 336 112", 5, "#86643c")}{leaf(60, 42, 60, 1.1)}{leaf(120, 40, 120, 1)}{leaf(410, 32, 60, 1.1)}{leaf(376, 30, 130, 1)}
{shaded("cone", "M336 104 C360 116 366 160 336 196 C306 160 312 116 336 104Z", *fur("#a8743c"), line("M314 130 q11 10 22 0 q11 10 22 0 M312 148 q12 10 24 0 q12 10 24 0 M318 166 q9 9 18 0 q9 9 18 0", 3, "#6b4622"))}
{feathers(144, 134, 176, 196, 4, 76, 15, ("#5a7a94", "#46637a"))}
{line("M168 100 L176 46 M206 96 L210 44", 6, "#5f7a94")}{"".join(line(f"M{x - 9} {y} q3 -12 6 0 M{x - 1} {y} q3 -12 6 0 M{x + 7} {y} q3 -12 6 0", 5, "#5f7a94") for x, y in ((174, 48), (208, 46)))}
{shaded("body", tube((136, 134, 12), (160, 132, 32), (204, 146, 44), (242, 172, 32)), *YEL, '<path d="M120 112 C160 96 220 100 256 140 L236 150 C200 124 160 118 126 128Z" fill="#26242b"/><path d="M110 150 C150 160 190 184 220 214 L160 220 L100 180Z" fill="#7f9440"/>')}
{at(226, 170, 0, '<g transform="scale(1 -1)">' + folded("w", 0, 0, -32, 116, 50, fur("#6b8aa4"), fur("#46637a"), 5, 1, line("M-50 -20 q8 18 0 38", 5, "#f7f4ee")) + '</g>')}
{at(262, 188, 24, '<g transform="scale(1 -1)">' + bill("b", 26, 0, 0, 24, 13, INKS) + shaded("head", "M-34 4 C-36 -22 -10 -34 14 -28 C30 -20 36 -2 26 12 C12 28 -28 28 -34 4Z", *INKS, '<path d="M-26 2 C-22 -8 0 -8 18 0 C20 10 10 20 -6 20 C-20 20 -28 12 -26 2Z" fill="#f7f4ee"/>') + '<circle cx="12" cy="-6" r="5" fill="#3a2a20" stroke="#6b6a70" stroke-width="1.6"/><circle cx="12" cy="-6" r="3" fill="#0f0e12"/><circle cx="14" cy="-4" r="1.5" fill="#fff"/></g>')}"""
save(__file__, ART)
