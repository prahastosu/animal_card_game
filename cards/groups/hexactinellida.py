"""Venus' flower basket, a tower of spun glass with a pair of shrimps locked in for life."""
from _soft import *

P = [(204, 292, 24), (208, 220, 44), (226, 140, 54), (262, 66, 48)]
s = smooth(P)
hoops = line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} Q{x + ny * 14:.0f} {y - nx * 14:.0f} {x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in s[1:30:2]), 4, "#ffffff")
ribs = line(" ".join("M" + " L".join(f"{x + nx * r * k:.0f} {y + ny * r * k:.0f}" for x, y, r, nx, ny in s) for k in (-.94, -.6, -.2, .2, .6, .94)), 4, "#ffffff")
cross = line(" ".join(f"M{x + nx * r * k:.0f} {y + ny * r * k:.0f} L{u + mx * q * (k + .4):.0f} {v + my * q * (k + .4):.0f}" for (x, y, r, nx, ny), (u, v, q, mx, my) in zip(s[1:27:4], s[5:31:4]) for k in (-.9, -.5, -.1, .3)), 2.4, "#cfe3f3")
shrimp = lambda x, y, r: at(x, y, r, '<path d="M-26 12 C-22 -14 14 -18 26 0 C16 10 -6 4 -12 16Z" fill="#f0866c"/><circle cx="19" cy="-3" r="2.600" fill="#17131c"/>' + line("M26 -2 l14 -8 M26 0 l15 0 M2 6 l0 9 M10 5 l3 9", 2.4, "#f0866c"), 1.35)
ART = f"""{deep("#16294a")}<path d="{tube(*P[:-1], (254, 86, 46))}" fill="#a9c9e8" fill-opacity=".28"/>{shrimp(224, 176, -40)}{shrimp(218, 224, -120)}{cross}{ribs}{hoops}{at(270, 46, 14, '<ellipse rx="48" ry="17" fill="#e6f1fa" stroke="#fff" stroke-width="5"/>' + line("M-34 -8 L20 14 M-14 -15 L38 8 M-36 6 L18 -15 M-10 15 L38 -7", 3, "#a9c4dc"))}
{line("M186 290 q-16 20 -34 24 M196 298 q-8 18 -20 26 M210 300 v26 M222 296 q10 18 24 24 M230 290 q16 16 36 18", 3, "#ffffff")}{bed("#5f7494", "#46587a")}{at(84, 262, 0, line("M0 40 V4 M0 20 l-14 -14 M0 24 l13 -12", 6, "#7a6a9c"))}"""
save(__file__, ART)
