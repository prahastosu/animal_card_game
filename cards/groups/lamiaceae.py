"""Lavender humming with bees, a sprig of mint in front: square stems and scented oil run in the family."""
from _plant import *


def lav(x, y, s, r):
    f = "".join(at(k * (9 if j else 0), -i * 17, k * 34, f'<path d="M0 4 C-10 -2 -10 -16 0 -22 C10 -16 10 -2 0 4Z" fill="{c}"/>') for i in range(8) for j, (k, c) in enumerate(((0, "#7a5fc0"), (1, "#8f74d6"), (-1, "#a48ae6"))))
    return at(x, y, r, line("M0 0 V230 M0 24 V40", 5, "#7f9c74") + f + at(0, -134, 0, '<path d="M0 6 C-8 -2 -7 -14 0 -20 C7 -14 8 -2 0 6Z" fill="#a48ae6"/>'), s)


bee = lambda x, y, k: at(x, y, 0, '<ellipse cx="-2" cy="-14" rx="8" ry="13" fill="#fff" fill-opacity=".9" transform="rotate(-20)"/><ellipse cx="7" cy="-13" rx="7" ry="12" fill="#fff" fill-opacity=".9" transform="rotate(16)"/><ellipse rx="17" ry="11" fill="#f0b42c"/>' + line("M-5 -10 V10 M4 -11 V11", 5, "#3a2a1c") + '<circle cx="16" cy="-1" r="7" fill="#3a2a1c"/>', k, abs(k))
mint = "".join(foliage(120, y, k * a, L, L * .56, c, "egg", 5, 9) for y, a, L, c in ((322, 78, 92, "#3f8f5c"), (290, 62, 88, "#4f9c64"), (262, 46, 74, "#5fae70"), (240, 28, 54, "#7fc48a")) for k in (1, -1)) + foliage(120, 236, 0, 40, 22, "#9cd6a4", "egg", 3, 7)
ART = f"""<rect width="448" height="333" fill="#e3ecf7"/><path d="M0 200 C120 170 320 176 448 200 V333 H0Z" fill="#c3b4e6"/><path d="M0 250 C120 226 320 230 448 250 V333 H0Z" fill="#a894d6"/><path d="M0 200 C120 170 320 176 448 200" fill="none" stroke="#a9c49c" stroke-width="9"/>{lav(60, 176, .8, -6)}{lav(404, 172, .84, 7)}{lav(226, 170, 1.06, -2)}{lav(290, 184, 1, 4)}{lav(348, 178, 1.02, 8)}{lav(172, 186, .94, -7)}{line("M120 340 V240", 6, "#7a5a6a")}{mint}{bee(280, 40, 1)}{bee(150, 60, -.9)}{line("M250 52 q-14 10 -28 4 M176 74 q12 12 24 6", 3, "#ffffff")}"""
save(__file__, ART)
