"""Giant centipede pouring itself over the ground: one pair of legs to every ring."""
from _bug import *

RED = fur("#a83a28")
P = [(56, 60, 10), (110, 96, 17), (108, 168, 19), (158, 236, 20), (240, 216, 20), (262, 138, 20), (324, 86, 19), (384, 132, 17)]
s = smooth(P)
rows = lambda d: [[(x, y), (x + nx * d * 30 + ny * 4, y + ny * d * 30 - nx * 4), (x + nx * d * 46 + ny * (14 + 8 * sin(i)), y + ny * d * 46 - nx * (14 + 8 * sin(i)))] for i, (x, y, r, nx, ny) in enumerate(s[3:66:3])]
ART = f"""{floor()}{leaf(330, 262, 20, 1.6, "#c98a4a", "#94602c")}{leaf(20, 236, -40, 1.3, "#b87a40", "#865226")}{line("M56 60 L24 36 L10 44 M56 60 L58 24 L46 12", 8, "#e89a3c")}
{legs(rows(1) + rows(-1), 8, ("", "#f0b03c", "#d98a2c"))}{line("M394 142 C420 138 436 116 434 90 M388 150 C402 176 404 200 392 224", 5, "#e89a3c")}
{shaded("body", tube(*P), *RED, line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} L{x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in s[4:66:3]), 3, "#6b2014"))}
{oval("head", 384, 134, 21, 18, fur("#c9502c"), rot=58)}{line("M372 156 q8 14 20 6 M404 134 q14 4 8 18", 7, "#5f1c12")}{facet(396, 126, 4, 4, "#1c0c08")}{facet(380, 146, 4, 4, "#1c0c08")}"""
save(__file__, ART)
