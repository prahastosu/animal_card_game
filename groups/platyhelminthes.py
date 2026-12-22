"""Planarian gliding away while its cut-off tail quietly grows a new head."""
from _soft import *

BR = fur("#8a6a4c")
eyes = lambda: "".join(f'<ellipse cx="{k * 11}" cy="-92" rx="8" ry="10" fill="#fff"/><circle cx="{k * 8}" cy="-91" r="4.500" fill="#17110d"/>' for k in (1, -1))
WORM = "M0 -124 C10 -118 20 -106 28 -96 C40 -98 50 -92 52 -84 C42 -78 32 -72 28 -62 C36 -20 38 40 26 84 C18 112 8 128 0 136 C-8 128 -18 112 -26 84 C-38 40 -36 -20 -28 -62 C-32 -72 -42 -78 -52 -84 C-50 -92 -40 -98 -28 -96 C-20 -106 -10 -118 0 -124Z"
gut = line("M0 -60 V20 M0 20 C-12 40 -14 80 -8 108 M0 20 C12 40 14 80 8 108", 5, "#5f452e") + line(" ".join(f"M0 {y} l{k * 18} -8" for y in range(-40, 20, 14) for k in (1, -1)), 3.4, "#5f452e")
stub = shaded("stub", "M0 -44 C16 -44 26 -28 28 -8 C30 24 14 52 0 62 C-14 52 -30 24 -28 -8 C-26 -28 -16 -44 0 -44Z", *BR, '<path d="M-40 -60 H40 V-14 C20 -6 -20 -6 -40 -14Z" fill="#e0c4a8"/>') + '<circle cx="-7" cy="-27" r="3" fill="#17110d"/><circle cx="7" cy="-27" r="3" fill="#17110d"/>'
ART = f"""{floor(("#a9c9b8", "#8fb4a0", "#c9e0d3"))}<g fill="#7f9c8c"><ellipse cx="390" cy="280" rx="44" ry="28"/><ellipse cx="50" cy="56" rx="40" ry="24"/><ellipse cx="96" cy="78" rx="20" ry="13"/></g>{at(248, 156, 56, shaded("worm", WORM, *BR, gut + shine("M-22 -40 C-28 0 -26 40 -20 70", 5, .25)) + eyes(), 1.12)}{at(76, 262, 20, stub, 1)}{line("M118 250 l14 -8 M150 232 l14 -8", 5, "#ffffff")}"""
save(__file__, ART)
