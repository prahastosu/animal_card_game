"""Nosema, a bee parasite: each spore fires a coiled harpoon tube to inject itself into a gut cell."""
from _germ import *


def spore(x, y, r, s):
    return at(x, y, r, '<ellipse rx="30" ry="50" fill="#5f6f8f"/><ellipse rx="25" ry="45" fill="#dbe4ef"/>' + line(" ".join(f"M-19 {b} Q0 {b + 10} 19 {b}" for b in range(-14, 26, 8)), 3.4, "#c9604c") + line("M0 -42 V-12", 4, "#c9604c") + '<circle cx="0" cy="32" r="6" fill="#5a2a8f"/>', s)


bee = at(128, 118, -8, '<ellipse cx="-6" cy="-56" rx="28" ry="50" fill="#fff" fill-opacity=".85" stroke="#b8c4cf" stroke-width="3" transform="rotate(-24 -6 -10)"/><ellipse cx="20" cy="-50" rx="24" ry="44" fill="#fff" fill-opacity=".85" stroke="#b8c4cf" stroke-width="3" transform="rotate(12 20 -10)"/>' + line("M6 34 l-6 24 M24 36 l2 24 M40 32 l12 20", 5, "#3a2a1c") + shaded("bee", "M20 -26 C-10 -40 -70 -34 -92 2 C-74 38 -20 44 20 28Z", *fur("#f0b02c"), line("M-12 -40 C-20 -10 -20 10 -10 42 M-40 -40 C-48 -10 -48 10 -38 44 M-66 -36 C-72 -10 -72 10 -64 40", 13, "#3a2a1c")) + '<circle cx="28" cy="0" r="32" fill="#d9942c"/><circle cx="66" cy="4" r="22" fill="#3a2a1c"/><ellipse cx="74" cy="0" rx="7" ry="11" fill="#7a6a5c"/>' + line("M72 -16 C80 -30 92 -30 98 -26 M64 -18 C68 -34 78 -40 86 -40", 4, "#3a2a1c"))
target = skin("M330 343 V250 C334 214 420 210 430 246 V343Z", "#f0a88c", 6) + nucleus(382, 300, 17, "#8a4fa8")
ART = f"""{close("#f3ead0", "#faf5e6")}{bee}{target}{line("M250 214 C276 176 296 160 318 176 C344 196 316 220 344 232 C356 238 366 244 372 254", 6, "#c9604c")}<circle cx="374" cy="260" r="9" fill="#5a2a8f"/>{spore(226, 244, 32, 1.05)}{spore(116, 262, -36, .8)}{spore(48, 288, 14, .6)}{spore(360, 84, 24, .84)}{spore(412, 140, -30, .56)}{spore(290, 60, -50, .5)}"""
save(__file__, ART)
