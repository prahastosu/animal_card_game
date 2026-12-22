"""Cyanophora: a one-celled alga whose blue-green solar cells are still nearly free-living bacteria."""
from _plant import *

GL = ("#f3fbe8", "#d6e8c4", "#9cb88a")
cyan = lambda n, x, y, r: at(x, y, r, shaded(n, "M-36 0 C-36 -34 -16 -42 0 -42 C16 -42 36 -34 36 0 C36 34 16 42 0 42 C-16 42 -36 34 -36 0Z", *fur("#2fa8a0"), '<circle r="13" fill="#8fe0d6"/>' + "".join(f'<circle r="{r_}" fill="none" stroke="#1f7f7a" stroke-width="3"/>' for r_ in (21, 29))))
dot = lambda x, y, s: at(x, y, 30, f'<ellipse rx="26" ry="18" fill="#b8d6b0"/><circle cx="-8" r="8" fill="#2fa8a0"/><circle cx="8" r="8" fill="#2fa8a0"/>' + line("M22 -8 q16 -10 26 0", 3, "#9cb88a"), s)
ART = f"""{close("#cfe3e6", "#e9f3f3")}{line("M322 118 C352 70 380 110 404 66 M318 128 C350 140 372 180 420 168", 6, "#9cb88a")}
{shaded("cell", "M92 186 C88 116 160 78 232 84 C296 88 338 106 334 138 C330 210 278 262 200 262 C138 262 96 238 92 186Z", *GL)}<path d="M312 104 C296 118 296 134 316 148" fill="none" stroke="#9cb88a" stroke-width="7"/>{cyan("c1", 168, 178, 14)}{cyan("c2", 246, 182, -12)}<circle cx="214" cy="118" r="19" fill="#c98ab0"/><circle cx="214" cy="118" r="8" fill="#8a4f78"/><g fill="#fffbe6"><circle cx="128" cy="222" r="7"/><circle cx="206" cy="238" r="8"/><circle cx="282" cy="130" r="7"/><circle cx="118" cy="150" r="6"/></g>{dot(52, 70, .8)}{dot(388, 268, .9)}{dot(76, 292, .6)}"""
save(__file__, ART)
