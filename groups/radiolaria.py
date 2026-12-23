"""Radiolarian: a living snow-globe of glass, spikes and windows, one shell inside another."""
from _germ import *

hexes = lambda R, h, c: "".join(at(x, y, 0, f'<path d="M0 {-h} L{h * .87:.1f} {-h / 2} V{h / 2} L0 {h} L{-h * .87:.1f} {h / 2} V{-h / 2}Z" fill="{c}"/>') for j in range(-6, 7) for i in range(-6, 7) for x, y in ((i * h * 2.15 + (j % 2) * h * 1.07, j * h * 1.86),) if x * x + y * y < (R - h) ** 2)
spikes = "".join(at(0, 0, a, f'<path d="M-8 -80 L0 {-140 if a % 90 else -158} L8 -80Z" fill="#fbf3dc"/><path d="M0 {-140 if a % 90 else -158} L8 -80 H2Z" fill="#c9b88c"/>') for a in range(0, 360, 30))
bell_ = at(382, 236, 12, line("M0 -84 V-60 M-34 46 L-46 78 M0 50 V84 M34 46 L46 78", 6, "#f7c9a0") + '<path d="M0 -66 C16 -60 18 -44 20 -32 C40 -14 42 20 40 48 H-40 C-42 20 -40 -14 -20 -32 C-18 -44 -16 -60 0 -66Z" fill="#f7c9a0"/><path d="M20 -32 C40 -14 42 20 40 48 H22 C26 20 26 -10 10 -34Z" fill="#d99c6c"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="7" fill="#5a3a6a"/>' for x, y in ((0, -44), (-12, -18), (10, -18), (-24, 6), (-2, 6), (20, 6), (-26, 30), (-4, 30), (20, 30))))
star_ = at(64, 262, 0, "".join(at(0, 0, a, '<path d="M0 0 L-9 -22 L0 -62 L9 -22Z" fill="#a8d9e0"/>') for a in range(0, 360, 60)) + '<circle r="24" fill="#a8d9e0"/>' + spots([(12 * cos(i * 1.05), 12 * sin(i * 1.05), 4) for i in range(6)] + [(0, 0, 4)], "#2c5068"))
ART = f"""{deep("#1f2450", "#8f9cd9")}{at(216, 164, 0, f'{spikes}<circle r="92" fill="#fbf3dc"/><path d="M40 -83 A92 92 0 0 1 -30 87 C40 70 70 -10 40 -83Z" fill="#dccfa8"/>{hexes(92, 11, "#4a4f8f")}<circle r="36" fill="#f09a5c" fill-opacity=".85"/><circle r="20" fill="#f7d06c"/>', .96)}{bell_}{star_}"""
save(__file__, ART)
