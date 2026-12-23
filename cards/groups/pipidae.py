"""African clawed frog hanging in the water with every leg out: eyes on top, tiny claws, no tongue."""
from _fish import *

OLIVE = fur("#8a8f5c")
web = "M0 -6 C20 -22 44 -34 66 -34 L58 -18 L74 -12 L62 0 L74 10 L56 14 L62 28 C40 26 18 16 0 6Z"
half = at(-92, -78, 196, shaded("w", web, *fur("#a8a874"), line("M4 -4 L62 -32 M6 -2 L72 -12 M6 1 L72 10 M4 4 L60 26", 3, "#6b7040") + "") + "".join(claw(x, y, r, 11, 3.4, "#2f2d20") for x, y, r in ((64, -33, -24), (72, -12, -8), (72, 10, 6)))) + shaded("sh", tube((-18, -92, 16), (-56, -88, 14), (-94, -78, 8)), *far(OLIVE)) + shaded("th", tube((-46, -30, 26), (-26, -64, 24), (-14, -92, 15)), *OLIVE) + line("M56 -40 C70 -62 92 -70 112 -62", 12, "#777c4c") + line("M112 -62 l20 -8 M112 -62 l22 2 M112 -62 l18 12 M112 -62 l8 -18", 4.5, "#a8a874")
ART = f"""<rect width="448" height="333" fill="#a9cfc4"/>{weed(30, 210)}{weed(54, 130, "#8fb85c")}{weed(420, 240)}{weed(396, 120, "#8fb85c")}{ripples((60, 40), (330, 36))}
<g transform="translate(238 160) rotate(-24) scale(.88)">{mirror(half)}
{shaded("body", "M-78 0 C-80 -44 -40 -62 6 -58 C44 -54 78 -40 96 -22 C104 -10 104 10 96 22 C78 40 44 54 6 58 C-40 62 -80 44 -78 0Z", *OLIVE, spots([(-46, -22, 8), (-20, 10, 9), (-52, 18, 7), (6, -30, 7), (14, 30, 8), (-14, -36, 6), (36, 4, 6), (-24, 40, 6), (44, -24, 5), (46, 28, 5)], "#5f6438") + line("M-58 -34 l16 -6 M-30 -48 l14 -2 M-58 34 l16 6 M-30 48 l14 2", 3, "#5f6438"))}
{look(74, -14, 6.5, "#e8c04c", "#3f4326")}{look(74, 14, 6.5, "#e8c04c", "#3f4326")}<circle cx="96" cy="-5" r="2" fill="#3f4326"/><circle cx="96" cy="5" r="2" fill="#3f4326"/></g>{bubbles(370, 220, "#ffffff")}"""
save(__file__, ART)
