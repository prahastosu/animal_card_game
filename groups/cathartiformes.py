"""Andean condor sunning itself on a crag: white ruff, bald comb-topped head, three-metre wings."""
from _feather import *

FLESH = fur("#c97a6a")
half = f"""{wing("w", [(18, 124, 20), (70, 96, 16), (124, 92, 11), (168, 74, 6)], (94, -40), (104, 58), 17, 21, ("#232128", "#33313a"), ("#e6e2da", "#cfc9bf"), INKS)}"""
ART = f"""{shaded("far", "M-10 300 L70 210 L120 250 L170 220 L460 300 V350 H-10Z", "#dcd6dc", "#c9c0cb", "#aca2b0")}{shaded("far2", "M250 350 L370 216 L460 290 V350Z", "#e6e0e6", "#d3cbd6", "#b8aebc")}{shaded("rock", "M120 350 C124 306 150 276 200 268 C250 262 300 276 320 304 L336 350Z", "#b5a9a4", "#8f827e", "#645955", line("M160 300 l26 12 l-4 24 M270 292 l16 26 M214 304 h36", 3, "#6f635f"))}
<g transform="translate(224 0)"><g id="half">{half}</g><use href="#half" transform="scale(-1 1)"/>
{feathers(0, 226, 70, 110, 7, 54, 17, ("#26242b", "#3a3842"))}{line("M-14 244 V268 M14 244 V268", 8, "#8a8088")}{perch(-14, 270, 1.300, "#8a8088")}{perch(14, 270, 1.300, "#8a8088")}
{shaded("body", "M0 98 C32 98 42 140 40 180 C38 224 20 254 0 254 C-20 254 -38 224 -40 180 C-42 140 -32 98 0 98Z", *INKS, line("M-16 150 q6 8 12 0 M6 150 q6 8 12 0 M-6 172 q6 8 12 0 M-20 192 q6 8 12 0 M8 192 q6 8 12 0 M-6 212 q6 8 12 0", 2.600, "#5c5a60"))}
{shaded("ruff", fuzz([(-30, 100, 12), (0, 108, 17), (30, 100, 12)], 5) + " M18 100 a12 12 0 1 1 24 0 a12 12 0 1 1 -24 0Z", *SNOW)}{shaded("neck", tube((0, 104, 13), (2, 84, 12), (6, 66, 14)), *FLESH)}</g>
{at(232, 56, 4, shaded("comb", "M-12 -12 C-10 -30 14 -34 30 -20 C34 -12 30 -6 22 -6Z", *fur("#a8483c")) + shaded("bill", "M14 -8 C32 -12 46 -6 48 8 C48 16 44 18 40 12 C32 10 22 12 14 10Z", *fur("#efe3c6")) + shaded("head", "M-20 4 C-22 -14 -4 -20 12 -15 C24 -10 24 6 16 13 C2 18 -18 18 -20 4Z", *FLESH) + look(6, -3, 4.200, "#7a3418", "#7a3a30"))}"""
save(__file__, ART)
