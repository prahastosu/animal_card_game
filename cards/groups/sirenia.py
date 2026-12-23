"""West Indian manatee grazing on seagrass: potato body, paddle tail, whiskery square lips."""
from _mammal import *

SKIN = fur("#8f959a")
BODY = [(92, 176, 22), (140, 168, 46), (204, 164, 58), (262, 170, 48), (304, 184, 36)]
grass = "".join(f'<path d="M{x} 312 C{x - 10} {312 - h * .4:.0f} {x + 10} {312 - h * .7:.0f} {x + b} {312 - h} C{x + 14} {312 - h * .6:.0f} {x} {312 - h * .3:.0f} {x + 9} 312Z" fill="{c}"/>'
                for x, h, b, c in [(20 + i * 23, 34 + (i * 17) % 38, (i * 7) % 15 - 6, ("#5f9a4a", "#78b05c")[i % 2]) for i in range(19)])
ART = f"""{sea(30, "#a9d8dc", "#f1fbfb")}{bubbles(404, 110, "#f1fbfb")}<path d="M0 304 C90 296 220 302 300 296 C360 292 410 298 448 296 V333 H0Z" fill="#d8c08c"/>{grass}
{shaded("ff", tube((286, 212, 15), (296, 246, 15), (282, 270, 10)), *far(SKIN))}
{shaded("tail", "M112 150 C84 146 54 130 24 138 C4 148 2 184 18 200 C46 216 86 204 114 192Z", *SKIN, line("M96 168 C70 166 48 160 26 156 M96 176 C70 180 46 182 22 180", 2.500, "#6d7378"))}
{trunk("body", BODY, SKIN, "#b9bcbc", line("M150 124 q-8 18 -4 34 M178 112 q-8 20 -4 38 M236 118 q8 16 4 34 M288 160 q-10 18 -4 40 M298 162 q-8 18 0 40", 3, "#70767b"))}
{shaded("f", tube((258, 212, 17), (262, 250, 18), (240, 278, 12)), *SKIN)}<path d="M232 288 v-6 M240 291 v-6 M248 288 v-6" stroke="#ded8c8" stroke-width="3" stroke-linecap="round"/>
{at(320, 186, 14, shaded("head", "M-32 -28 C-18 -44 10 -42 28 -28 C44 -20 62 -14 68 2 C74 20 66 38 50 38 C34 40 20 32 4 34 C-20 34 -40 4 -32 -28Z", *SKIN) + shaded("lip", "M36 -8 C52 -14 68 -8 72 6 C76 24 68 42 54 42 C40 40 30 28 30 12 C30 2 32 -4 36 -8Z", *fur("#a5a9aa")) + spots([(48, 8, 1.600), (56, 6, 1.600), (52, 16, 1.600), (60, 16, 1.600), (50, 25, 1.600), (58, 26, 1.600)], "#62686d") + line("M62 10 l12 4 M62 20 l12 7 M58 30 l8 10", 1.400, "#fff6e8") + look(18, -12, 4.200, "#2a2422", "#565c61") + '<ellipse cx="56" cy="-7" rx="4" ry="2.400" fill="#3f4448"/>', 1.0)}"""
save(__file__, ART)
