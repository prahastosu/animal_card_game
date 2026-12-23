"""Chloroflexus: gliding threads that paint hot-spring mats orange and green."""
from _germ import *

strand = lambda P, c: rod(P, c) + rings(P, 7, 2, germ(c)[2], 5, (len(P) - 1) * 10 - 4, .72, -.72)
wave_ = lambda y, a, p, w: [(x, y + a * sin(x / 62 + p), w) for x in range(-30, 500, 48)]
steam = line("M80 70 q-16 -16 0 -32 t0 -32 M214 60 q-16 -16 0 -32 t0 -32 M352 72 q-16 -16 0 -32 t0 -32", 8, "#ffffff")
ART = f"""<rect width="448" height="333" fill="#cfe6ee"/>{steam}<path d="M0 92 C120 78 320 84 448 94 V333 H0Z" fill="#7fc9d6"/><path d="M0 116 C120 106 320 108 448 118 V333 H0Z" fill="#f0a84c"/><path d="M0 206 C120 194 320 198 448 208 V333 H0Z" fill="#6f9c4c"/><path d="M0 292 C120 282 320 286 448 294 V333 H0Z" fill="#8a4f3c"/>{strand(wave_(146, 12, 0, 13), "#d9702c")}{strand(wave_(184, 11, 2, 13), "#e88a3c")}{strand(wave_(232, 12, 1, 14), "#4f9048")}{strand(wave_(272, 10, 3.4, 13), "#3f7f44")}<g fill="#ffffff" fill-opacity=".8"><circle cx="120" cy="104" r="5"/><circle cx="260" cy="102" r="6"/><circle cx="380" cy="108" r="4"/></g>"""
save(__file__, ART)
