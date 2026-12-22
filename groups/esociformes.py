"""Northern pike hanging motionless in the reeds, fins far back like an arrow."""
from _fish import *

GREEN = fur("#6f8a3c")
P = [(70, 178, 12), (120, 174, 25), (190, 172, 34), (262, 172, 34), (312, 176, 27), (352, 184, 17), (396, 190, 9)]
pale = "".join(dots(P, 4, 4, "#e6e6a0", o, 5 + i % 2 * 2, 42, 1.8) for i, o in enumerate((.7, .35, 0, -.35)))
reeds = lambda xs: "".join(line(f"M{x} 304 C{x} 220 {x + b} 120 {x + b * 1.6:.0f} {h}", 9, c) for x, b, h, c in xs)
ART = f"""{reeds(((60, 6, 20, "#5a8a38"), (110, -8, 40, "#7fae4c"), (230, 8, 10, "#5a8a38"), (330, -6, 30, "#7fae4c"), (420, 6, 20, "#5a8a38")))}{bed("#a8925f", "#7a6740")}
{caudal("t", 76, 178, 0, 56, 52, 52, .55, fur("#b0803c"), 5)}{fan("d", 128, 152, 232, 48, 44, fur("#b0803c"), 5)}{fan("a", 132, 198, 128, 46, 40, fur("#b0803c"), 5)}{fan("pf", 304, 196, 66, 36, 26, far(GREEN), 4)}
{shaded("jaw", tube((330, 204, 13), (366, 204, 9), (402, 198, 5)), *far(GREEN))}{fangs([(x, 200, -6) for x in (362, 374, 386, 396)], w=2.2)}
{trunk("body", P, GREEN, "#f1ecc8", pale, low=.97, deep=.42)}{fan("p", 276, 194, 120, 42, 32, fur("#b0803c"), 5)}{fan("v", 196, 202, 118, 34, 28, fur("#b0803c"), 4)}
{line("M308 150 C298 168 300 188 312 202", 3.2, "#44561f")}{line("M400 196 C376 200 354 202 336 198", 3, "#3a4a1c")}{look(340, 168, 6.5, "#f0d04c", "#3a4a1c")}{line("M352 170 L388 184", 4, "#44561f")}
{reeds(((28, 10, 60, "#7fae4c"), (170, -10, 90, "#6f9f44"), (440, -8, 90, "#7fae4c")))}"""
save(__file__, ART)
