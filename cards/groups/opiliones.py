"""Harvestman tiptoeing over a mossy log: a one-piece body slung between stilts."""
from _bug import *

RUST = fur("#a8643c")
row = lambda dy, xs: [[(224 + x * .1, 176 + dy), (224 + x * .55, 60 + abs(x) * .16 + dy), (224 + x * .92, 170 + dy), (224 + x, 262 + dy), (224 + x * 1.06, 266 + dy)] for x in xs]
ART = f"""{shaded("log", "M-10 262 C100 244 340 244 458 262 V343 H-10Z", *fur("#8a6844"), line("M30 292 h90 M160 304 h120 M320 290 h90 M70 318 h60", 4, "#6b4c2e"))}<path d="M-10 264 C40 240 90 262 130 250 C170 262 230 238 280 250 C330 240 400 262 458 252 V268 C400 282 350 262 300 272 C240 262 180 282 120 268 C80 280 30 266 -10 280Z" fill="#7faa4c"/>
{legs(row(-8, (-150, -52, 62, 164)), 5.5, far(RUST))}{oval("body", 224, 172, 44, 30, RUST, '<path d="M-44 -30 H44 V-6 C20 8 -20 8 -44 -6Z" fill="#6b3a20"/>' + "".join(f'<circle cx="{x}" cy="6" r="3" fill="#e8c090"/>' for x in (-24, -8, 8, 24)))}{line("M234 144 q6 -10 12 0", 9, "#6b3a20")}{facet(240, 142, 5.5, 5.5, "#14100c")}
{legs([[(262, 182), (280, 196), (276, 210)]], 6, RUST)}{legs(row(4, (-178, -92, 104, 186)), 7, RUST)}"""
save(__file__, ART)
