"""Ichthyosporea: a fish parasite that swells into a ball of nuclei, then bursts into tiny crawlers."""
from _germ import *

big = ball_germ(268, 180, 98, "#6fb8a8") + "".join(nucleus(round(268 + q * cos(radians(a))), round(180 + q * sin(radians(a))), 11, "#7a4fa8") for q, a in [(0, 0)] + [(32, a) for a in range(0, 360, 60)] + [(60, a) for a in range(15, 375, 33)])
crawl = lambda x, y, r, s=1: at(x, y, r, skin("M-18 0 C-16 -18 4 -20 10 -10 C20 -16 32 -10 28 0 C34 10 18 14 10 10 C2 20 -20 16 -18 0Z", "#8fcfbf", 3) + nucleus(-2, 0, 6, "#7a4fa8"), s)
ART = f"""{water("#c3e0ec", "#a9cfe0")}{fish("fi", 94, 92, 180, 1.7, fur("#e0935c"))}{"".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ffffff" stroke="#3f7f74" stroke-width="2"/>' for x, y in ((70, 84), (88, 98), (104, 82), (84, 72)))}{big}{crawl(400, 96, -30)}{crawl(416, 160, 10)}{crawl(404, 226, 40)}{crawl(372, 288, 60)}{crawl(150, 284, 140)}{crawl(100, 236, 170)}{crawl(48, 292, 160, .8)}{crawl(330, 46, -60, .9)}"""
save(__file__, ART)
