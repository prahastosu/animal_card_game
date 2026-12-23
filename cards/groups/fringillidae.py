"""European goldfinch clinging to a thistle, pulling out the down."""
from _feather import *

TAN = fur("#c99a68")
thistle = lambda n, x, y, s: at(x, y, 0, "".join(line(f"M0 -10 L{34 * cos(radians(a)):.0f} {-14 + 38 * sin(radians(a)):.0f}", 5, ("#b85cc4", "#d07fd9")[i % 2]) for i, a in enumerate(range(-150, -29, 12))) + shaded(n, "M-20 -8 C-28 18 -14 34 0 34 C14 34 28 18 20 -8 C10 -14 -10 -14 -20 -8Z", *fur("#6f9a4c"), line("M-14 2 l7 7 l7 -7 l7 7 l7 -7 M-14 16 l7 7 l7 -7 l7 7 l7 -7", 2.6, "#456a2c")), s)
ART = f"""{line("M312 340 C306 270 318 220 310 160 M250 340 C240 290 220 262 176 246 M316 260 C350 230 380 220 392 176", 7, "#6f9a4c")}{at(314, 250, 0, '<path d="M0 0 L30 -22 L34 -8 L60 -14 L54 2 L78 8 L48 18 L30 12 L0 14Z" fill="#5a8a38"/>')}{at(250, 316, 0, '<path d="M0 0 L-30 -14 L-34 -2 L-60 -4 L-50 8 L-70 18 L-38 20 L0 14Z" fill="#5a8a38"/>')}{thistle("t1", 310, 142, 1.15)}{thistle("t2", 392, 162, .85)}
{feathers(104, 232, 140, 160, 4, 58, 14, ("#26242b", "#3a3842"))}{line("M62 262 l6 7 M78 246 l5 6", 4, "#f7f4ee")}
{line("M190 216 L212 246 M164 224 L186 248", 6, "#c98a70")}{"".join(line(f"M{x - 7} {y} q3 13 6 0 M{x} {y} q3 13 6 0 M{x + 7} {y} q3 13 6 0", 5, "#c98a70") for x, y in ((208, 252), (182, 246)))}
{shaded("body", tube((104, 230, 13), (134, 206, 34), (176, 172, 43), (210, 134, 32)), *TAN, '<path d="M120 256 C156 236 176 210 184 180 C196 170 210 176 216 190 L200 250 H120Z" fill="#f7f1e4"/>')}
{folded("w", 188, 160, -36, 128, 54, INKS, INKS, 5, 0, '<path d="M-20 -14 C-44 -20 -72 -14 -90 4 L-84 16 C-66 6 -44 2 -22 6Z" fill="#f7c92c"/>')}{"".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#f7f4ee"/>' for x, y in ((98, 224), (110, 232), (122, 236)))}
{at(222, 108, 14, bill("b", 28, 2, 4, 32, 18, fur("#eadcc4")) + shaded("head", "M-34 6 C-36 -22 -10 -34 14 -28 C32 -20 36 -2 26 14 C12 28 -28 28 -34 6Z", *fur("#f7f1e4"), '<path d="M-44 -40 H8 C0 -28 -10 -22 -14 -10 C-16 2 -20 8 -26 12 H-44Z" fill="#26242b"/><path d="M40 -26 C20 -30 4 -22 0 -8 C-2 8 8 18 20 20 H40Z" fill="#d9302a"/>') + look(10, -6, 5, "#1c1410", "#26242b"))}
<g fill="#ffffff" stroke="#c9d0c4" stroke-width="1.6"><circle cx="346" cy="76" r="5"/><circle cx="376" cy="54" r="5"/><circle cx="330" cy="46" r="4"/></g>{line("M346 81 v12 M376 59 v12 M330 50 v10", 2, "#a8a89c")}"""
save(__file__, ART)
