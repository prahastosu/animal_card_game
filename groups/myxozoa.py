"""Myxobolus spores under the microscope: jellyfish kin shrunk to a few cells and a harpoon, waiting for a fish."""
from _soft import *

SP = ("#f3ecff", "#b8a4e0", "#7f6ab4")
zig = line(" ".join(f"M-7 {y} L7 {y + 5} L-7 {y + 10}" for y in range(-22, 18, 10)), 2.6, "#fff")


def spore(n, x, y, r, s, fired=False):
    shot = line("M-18 -84 C-30 -120 -4 -130 -20 -160 C-30 -180 -8 -186 -14 -204", 3.4, "#e0508c") if fired else ""
    return at(x, y, r, shot + shaded(n, "M0 -92 C40 -84 66 -30 62 18 C58 66 32 88 0 88 C-32 88 -58 66 -62 18 C-66 -30 -40 -84 0 -92Z", *SP) + f'<path d="M0 -80 C32 -70 52 -26 50 16 C46 56 26 76 0 76 C-26 76 -46 56 -50 16 C-52 -26 -32 -70 0 -80Z" fill="none" stroke="#7f6ab4" stroke-width="3"/>'
              + "".join(at(k * 21, -28, k * 14, f'<ellipse rx="14" ry="34" fill="#e0508c"/>' + zig) for k in (1, -1)) + '<ellipse cy="42" rx="32" ry="22" fill="#d9cbf3"/><circle cx="-11" cy="42" r="8" fill="#7f6ab4"/><circle cx="11" cy="44" r="8" fill="#7f6ab4"/>' + shine("M-46 -14 C-42 -40 -32 -54 -22 -62", 6, .6), s)


ART = f"""{water("#dfe9f3")}<circle cx="224" cy="166" r="214" fill="#eef4fa"/>{at(330, 74, 172, '<path d="M90 0 C44 -48 -44 -48 -88 0 L-136 -40 C-124 -14 -124 14 -136 40 L-88 0 C-44 48 44 48 90 0Z" fill="#cfdcea"/><circle cx="56" cy="8" r="6" fill="#eef4fa"/>', .9)}
{spore("b", 88, 116, -24, .62)}{spore("c", 372, 250, 30, .7)}{spore("d", 70, 270, 60, .42)}{spore("a", 226, 206, 12, 1.12, True)}"""
save(__file__, ART)
