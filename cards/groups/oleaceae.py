"""Olive branch, silver under every leaf; some of the trees still fruiting are older than Rome."""
from _plant import *

TW = [(-10, 90), (100, 110), (210, 96), (320, 120), (460, 80)]
ol = lambda n, x, y, r, c, s=1: at(x, y, r, line("M0 -30 V-46", 4, "#8a8a5c") + oval(n, 0, 0, 24 * s, 32 * s, fur(c), "") + shine(f"M{-13 * s:.0f} {-2 * s:.0f} C{-13 * s:.0f} {-14 * s:.0f} {-9 * s:.0f} {-20 * s:.0f} {-4 * s:.0f} {-23 * s:.0f}", 5, .5))
drop = '<path d="M368 214 C346 250 344 272 368 276 C392 272 390 250 368 214Z" fill="#d9c43c"/><path d="M368 214 C390 250 392 272 368 276 C380 262 378 240 368 214Z" fill="#b8a02c"/>'
ART = f"""{close("#dde8e6", "#eff5f3")}{sprig(TW, lambda x, y, r, t: foliage(x, y, r, 112, 23, "#6f9070" if t * 30 % 2 < 1 else "#a3b8a0", "oval", 0), 5, 3, lean=52)}{stalk(TW, 10, "#8a7a60")}{ol("o1", 110, 166, 8, "#7f9c3c", 1.15)}{ol("o2", 172, 176, -6, "#5a3f60", 1.2)}{ol("o3", 238, 156, 6, "#8fae4c", 1.15)}{ol("o4", 292, 186, -8, "#5a3f60", 1.15)}{ol("o5", 54, 178, 10, "#5a3f60")}<ellipse cx="368" cy="296" rx="62" ry="16" fill="#e8d95c"/><ellipse cx="368" cy="294" rx="40" ry="9" fill="#f3e98c"/>{drop}{at(210, 288, 0, ol("o6", 0, 0, 84, "#7f9c3c", 1.1))}{at(140, 296, 0, ol("o7", 0, 0, 70, "#5a3f60", 1))}"""
save(__file__, ART)
