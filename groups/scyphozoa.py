"""Lion's mane jellyfish pulsing through cold water with a kilometre of sting in tow."""
from _soft import *

RED = fur("#d9562c")
strands = "".join(line(f"M{x} 136 C{x - 26 + i % 3 * 8} {190 + i % 2 * 14} {x + 24 - i % 4 * 10} 250 {x - 30 + i % 5 * 9} {300 + i % 3 * 16}", 3.4, ("#f0a05c", "#d9703c", "#f7c08c")[i % 3]) for i, x in enumerate(range(118, 334, 11)))
ruffle = lambda x, d, c: line(f"M{x} 130 " + " ".join(f"q{14 if i % 2 else -14} 14 {d} 24" for i in range(6)), 17, c)
ART = f"""{deep("#17365c", "#5f8ab4")}{strands}{ruffle(190, -4, "#e8875c")}{ruffle(258, 2, "#e8875c")}{ruffle(224, -1, "#f7b48c")}
{shaded("bell", "M92 138 C84 74 146 26 224 26 C302 26 364 74 356 138 C346 154 334 140 322 146 C308 158 296 140 280 148 C264 160 250 142 232 150 C214 160 200 142 182 150 C166 158 154 140 138 148 C124 156 108 140 92 138Z", *RED, line("M224 26 V160 M190 30 C170 70 160 110 160 156 M258 30 C278 70 288 110 288 156 M156 42 C126 74 116 110 116 150 M292 42 C322 74 332 110 332 150", 6, "#b8401c") + shine("M124 92 C136 66 160 50 186 44", 10, .45))}{fish("f", 60, 236, 200, .7, fur("#9ab4d0"))}{fish("f2", 398, 90, 10, .6, fur("#9ab4d0"))}"""
save(__file__, ART)
