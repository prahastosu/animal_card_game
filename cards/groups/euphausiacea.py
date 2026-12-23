"""Antarctic krill by the million under the ice, what the biggest whales eat."""
from _bug import *

PINK = fur("#f0866c")
P = [(-116, 28, 9), (-76, 10, 14), (-30, -2, 18), (16, -6, 22), (60, 0, 20), (92, 6, 11)]
one = f'''{line("M92 -4 C130 -24 160 -20 186 -30 M94 4 C130 4 154 18 178 18", 3.4, "#d9604c")}{line(" ".join(f"M{x} {y} q10 18 -2 {h}" for x, y, h in ((78, 14, 30), (66, 16, 36), (54, 18, 40), (42, 18, 42), (30, 18, 42), (18, 18, 40))), 4, "#d9604c")}{line(" ".join(f"M{x} {y} q-2 14 -16 22" for x, y in ((-12, 18), (-30, 18), (-48, 22), (-66, 26), (-82, 30))), 7, "#f7a890")}
{fan("t", -116, 28, 166, 40, 44, PINK, 3)}{shaded("body", tube(*P), *PINK, rings(P, 5, 1, "#c9543c", 6, 28) + '<ellipse cx="44" cy="0" rx="17" ry="9" fill="#8fae4c"/>' + line("M22 -28 C14 -10 16 6 24 20", 4, "#c9543c"))}<path d="M84 -4 L112 -4 L88 4Z" fill="#f0866c"/><circle cx="90" cy="6" r="11" fill="#17131c"/><circle cx="87" cy="2" r="3" fill="#fff"/>'''
mini = '<path d="M-26 8 C-14 -8 14 -10 24 0 C10 10 -10 6 -26 8Z" fill="#e8907c"/><circle cx="19" cy="0" r="3" fill="#17131c"/><path d="M-12 8 l-3 6 M-4 7 l-3 7 M4 7 l-2 7" stroke="#e8907c" stroke-width="2"/>'
ART = f"""<rect width="448" height="333" fill="#3f86ac"/><path d="M0 0 H448 V30 L400 44 L352 26 L290 50 L236 30 L170 46 L110 26 L50 42 L0 28Z" fill="#e6f3f8"/><path d="M0 28 L50 42 L110 26 L170 46 L236 30 L290 50 L352 26 L400 44 L448 30" fill="none" stroke="#b9dbe8" stroke-width="6"/>
{"".join(at(x, y, -8 + i % 3 * 5, mini, .9 + i % 3 * .15) for i, (x, y) in enumerate(((50, 90), (112, 76), (182, 88), (258, 82), (330, 90), (404, 78), (36, 262), (96, 288), (164, 270), (230, 296), (300, 276), (372, 290), (418, 246), (30, 170), (424, 128), (60, 310), (330, 312))))}{at(212, 180, -8, one, 1.18)}"""
save(__file__, ART)
