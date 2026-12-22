"""Emperor dragonfly patrolling its pond, all four wings working separately."""
from _bug import *

GRN = fur("#6fae3c")
BLU = fur("#2f8ad0")
P = [(0, -8, 12), (0, 20, 9), (0, 80, 8), (0, 146, 7)]
fore = "M12 -40 C60 -64 130 -78 178 -66 C190 -58 184 -46 168 -42 C120 -26 60 -20 14 -26Z"
hind = "M12 -24 C60 -26 126 -16 166 4 C176 14 168 24 152 24 C104 26 44 16 14 -8Z"
half = glass(fore, "M16 -34 C70 -52 130 -62 176 -58 M16 -30 C70 -38 130 -46 172 -48 M60 -52 L64 -28 M88 -58 L92 -32 M116 -62 L120 -36 M142 -64 L146 -42", ink="#5f7a94") + glass(hind, "M16 -20 C70 -14 120 -2 160 14 M16 -14 C60 2 100 12 140 20 M58 -24 L52 8 M88 -20 L82 18 M116 -14 L112 22 M140 -6 L136 22", ink="#5f7a94") + '<path d="M150 -68 l16 0 l-1 6 l-15 1Z M140 -6 l15 6 l-2 5 l-14 -5Z" fill="#33475c"/>' + line("M3 148 l6 14", 5, "#1c4f80")
pad = lambda x, y, r, s: at(x, y, r, '<path d="M0 0 L50 -14 A52 52 0 1 0 50 14Z" fill="#5a9a4c"/>' + line("M0 0 L-46 0 M0 0 L-30 -36 M0 0 L-30 36 M0 0 L10 -46 M0 0 L10 46", 2.6, "#3f7a38"), s)
ART = f"""<rect width="448" height="333" fill="#8fc4c0"/><g fill="none" stroke="#b4dcd8" stroke-width="4"><ellipse cx="110" cy="70" rx="60" ry="22"/><ellipse cx="110" cy="70" rx="32" ry="11"/></g>{pad(56, 276, -30, 1.1)}{pad(400, 60, 160, 1)}{pad(396, 300, 60, .7)}
{at(230, 156, 28, f'''{flip(half)}{shaded("tail", tube(*P), *BLU, '<path d="M-3 -20 H3 V160 H-3Z" fill="#1c3a5c"/>' + line(" ".join(f"M-14 {y} h28" for y in range(16, 146, 18)), 3, "#1c4f80"))}{shaded("chest", tube((0, -44, 14), (0, -28, 19), (0, -8, 13)), *GRN, line("M-10 -42 L-16 -12 M10 -42 L16 -12", 4, "#3f6b20"))}{facet(-9, -62, 12, 13, "#2f7a9c", 24)}{facet(9, -62, 12, 13, "#2f7a9c", -24)}<path d="M-6 -72 H6 L4 -78 H-4Z" fill="#6fae3c"/>''', 1.08)}"""
save(__file__, ART)
