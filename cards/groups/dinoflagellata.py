"""Dinoflagellates: an armoured Ceratium and a night wave lit blue by Noctiluca."""
from _germ import *

C = "#e0905c"
a, b, w = germ(C)
cer = at(158, 162, -10, whip(20, 14, 62, 110, w, 8, 40) + skin("M-8 -128 L6 -128 L16 -52 C44 -40 54 -20 54 0 C54 26 40 40 30 50 L48 110 L34 112 L10 60 C-2 62 -10 60 -18 56 L-52 100 L-64 90 L-42 40 C-54 26 -56 10 -54 -4 C-52 -24 -40 -42 -16 -52Z", C, 6, line("M-52 -6 C-20 12 20 12 52 -2 M-50 8 C-20 26 20 26 52 12", 4, w) + line("M0 -120 V-54 M-16 -50 C-22 -30 -22 -10 -18 2 M18 -48 C24 -30 24 -12 20 2 M-14 24 L-18 50 M16 24 L20 46", 3, w)) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#a85424"/>' for x, y in ((-34, -20), (0, -28), (36, -20), (-32, 32), (0, 40), (32, 28))))
noc = lambda x, y, s: at(x, y, 0, '<circle r="40" fill="#5fd9f7" fill-opacity=".22"/><circle r="26" fill="#a8f0ff" fill-opacity=".75" stroke="#e6fbff" stroke-width="3"/>' + line("M0 24 C-2 6 8 0 18 -10 M0 10 L-14 -4", 3, "#3fa8d0") + line("M0 26 C10 40 26 36 32 48", 4, "#a8f0ff"), s)
ART = f"""<rect width="448" height="333" fill="#142444"/><g fill="#dfe8ff">{"".join(f'<circle cx="{(i * 89 + 30) % 448}" cy="{(i * 43 + 12) % 120}" r="{1.6 + i % 3 * .6:.1f}"/>' for i in range(20))}</g><path d="M0 150 C90 120 170 170 260 130 C330 100 400 110 448 130 V333 H0Z" fill="#1f4a80"/><path d="M0 150 C90 120 170 170 260 130 C330 100 400 110 448 130" fill="none" stroke="#6fe6ff" stroke-width="9"/><path d="M0 238 C100 210 200 250 300 222 C360 206 410 214 448 224 V333 H0Z" fill="#1a3a68"/><path d="M0 238 C100 210 200 250 300 222 C360 206 410 214 448 224" fill="none" stroke="#3fb8e6" stroke-width="6"/>{noc(330, 176, 1.1)}{noc(404, 240, .8)}{noc(286, 276, .95)}{noc(370, 300, .7)}{noc(44, 284, .8)}{cer}"""
save(__file__, ART)
