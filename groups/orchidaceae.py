"""Moth orchid: a spray of flowers posing as moths in flight, clinging to bark by its bare roots."""
from _plant import *


def orchid(x, y, s, r=0):
    return at(x, y, r, petals(0, 0, 3, 56, 19, "#f7d3e6", 0, "round", edge="#d98ab8") + "".join(f'<path d="M0 0 C{k * 20} -36 {k * 60} -50 {k * 72} -20 C{k * 78} 8 {k * 48} 26 0 6Z" fill="#fdeaf4" stroke="#d98ab8" stroke-width="2.500"/>' + line(f"M{k * 14} -4 L{k * 56} -22 M{k * 14} 0 L{k * 60} -4 M{k * 14} 4 L{k * 50} 10", 2.4, "#e8a0c9") for k in (1, -1))
              + '<path d="M0 0 C-26 4 -26 22 -12 24 C-8 40 -4 44 0 46 C4 44 8 40 12 24 C26 22 26 4 0 0Z" fill="#c9307a"/><path d="M-7 2 C-7 -12 7 -12 7 2 C5 8 -5 8 -7 2Z" fill="#fff3d0"/><circle cy="10" r="5" fill="#f7c93c"/>', s)


ST = [(120, 262), (130, 180), (170, 90), (260, 48), (370, 80), (424, 150)]
root = line("M110 270 C90 300 110 320 80 340 M126 274 C130 300 150 310 146 340 M140 270 C180 284 180 310 214 330 M96 268 C60 280 50 300 20 300", 9, "#b8c9b0")
ART = f"""{close("#cbe0d8", "#e2efe9")}<path d="M-10 286 C100 262 330 270 458 290 V343 H-10Z" fill="#7a5a40"/>{line("M20 312 h70 M200 304 h90 M330 318 h90", 5, "#5f452f")}{root}{foliage(118, 268, -78, 116, 46, "#3f7a3c", "strap", 0, bend=-18)}{foliage(122, 270, 80, 124, 48, "#3f7a3c", "strap", 0, bend=18)}{stalk(ST, 7, "#7f8f4c")}{foliage(120, 270, -46, 104, 44, "#5f9c45", "strap", 0, bend=-24)}{foliage(122, 272, 48, 104, 44, "#5f9c45", "strap", 0, bend=24)}
{at(424, 152, 20, '<ellipse rx="10" ry="14" fill="#b8c96c"/>')}{at(402, 116, 10, '<ellipse rx="13" ry="17" fill="#e8b4d0"/>')}{orchid(346, 96, .9, 14)}{orchid(256, 94, 1.12, 4)}{orchid(160, 128, 1.1, -10)}"""
save(__file__, ART)
