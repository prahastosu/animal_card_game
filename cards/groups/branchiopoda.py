"""Water flea, clear as glass: one big eye, a beating heart and a back full of eggs."""
from _bug import *

GRN = ("#eef7d6", "#c9e0a0", "#8fae66")
half_arm = "M286 104 C330 84 356 48 396 40 M330 78 C360 84 380 78 410 88"
ART = f"""<rect width="448" height="333" fill="#a9d6d0"/>{line("M60 40 l30 10 M50 60 l20 24 M380 260 l30 -8 M400 280 l10 20", 6, "#8fc4b4")}<g fill="#6fae5c"><circle cx="62" cy="120" r="7"/><circle cx="80" cy="236" r="9"/><circle cx="392" cy="180" r="8"/><circle cx="350" cy="290" r="6"/><circle cx="120" cy="52" r="6"/></g>
{line(half_arm, 9, "#a8c47c")}{line("M396 40 l16 -12 M396 40 l20 0 M410 88 l18 -4 M410 88 l14 10 M362 58 l4 -18 M374 80 l10 14", 4, "#a8c47c")}{line("M150 268 L110 312", 7, "#8fae66")}
{shaded("shell", "M300 92 C306 56 276 36 246 44 C186 54 136 110 130 182 C126 226 136 256 152 274 C190 280 244 262 272 220 C290 190 282 160 276 142 C288 134 296 118 300 92Z", *GRN, line("M146 240 L250 150 M140 200 L220 110 M190 262 L276 180 M160 160 L262 236 M170 112 L276 200", 2, "#b4cc88"))}
{line("M262 86 C236 108 224 140 230 172 C234 204 220 230 196 240", 13, "#6f9a3c")}<g fill="#4f7a3c">{"".join(f'<circle cx="{x}" cy="{y}" r="12"/>' for x, y in ((166, 176), (178, 206), (192, 156), (160, 204), (190, 182)))}</g>{oval("heart", 206, 112, 12, 9, fur("#e0604c"), rot=-40)}
{line("M252 160 q16 6 14 20 M248 178 q16 6 12 22 M240 196 q14 8 8 20", 6, "#a8c47c")}{facet(268, 74, 15, 15, "#17131c")}<path d="M296 96 L306 112 L288 110Z" fill="#8fae66"/>"""
save(__file__, ART)
