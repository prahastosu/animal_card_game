"""Entomophthora: the fungus that makes a fly climb high, spread its wings, and burst out as a white halo of spores."""
from _germ import *

halo = "".join(f'<circle cx="{224 + q * cos(i * 2.4):.0f}" cy="{160 + q * .8 * sin(i * 2.4):.0f}" r="{3 + i % 3}" fill="#ffffff"/>' for i in range(90) for q in (76 + (i * 37) % 84,))
wing = lambda k: f'<path d="M{224 + k * 16} 120 C{224 + k * 60} 70 {224 + k * 130} 50 {224 + k * 146} 78 C{224 + k * 146} 104 {224 + k * 70} 140 {224 + k * 18} 144Z" fill="#e3eef5" fill-opacity=".85" stroke="#8a9cab" stroke-width="3"/>' + line(f"M{224 + k * 22} 128 L{224 + k * 132} 80 M{224 + k * 60} 112 L{224 + k * 120} 100", 2.6, "#8a9cab")
fuzz = "".join(line(f"M{224 - 40 * k} {y} l{-20 * k} 6", 8, "#ffffff") for y in (170, 196, 222) for k in (1, -1))
ab = shaded("ab", "M184 150 C172 190 184 250 224 268 C264 250 276 190 264 150Z", *fur("#5f5a66"), line("M160 170 Q224 188 290 170 M160 198 Q224 218 290 198 M160 228 Q224 246 290 228", 14, "#fffdf6"))
legs = line("M196 128 C160 130 150 150 128 152 M196 140 C166 160 156 190 134 206 M252 128 C288 130 298 150 320 152 M252 140 C282 160 292 190 314 206 M204 112 C186 96 180 86 164 82 M244 112 C262 96 268 86 284 82", 6, "#2f2a33")
ART = f"""{close("#cfdfb8", "#dfebcc")}<path d="M224 343 C216 240 220 120 214 -10 H236 C232 120 236 240 240 343Z" fill="#7fae4c"/>{foliage(226, 330, -70, 180, 70, "#6f9c45", "oval", 5)}{foliage(226, 330, 70, 180, 70, "#7fae4c", "oval", 5)}{halo}{legs}{fuzz}{ab}{wing(1)}{wing(-1)}{shaded("th", "M190 136 C188 104 204 92 224 92 C244 92 260 104 258 136 C250 158 198 158 190 136Z", *fur("#4a4552"), line("M212 96 V150 M236 96 V150", 4, "#2f2a33"))}<ellipse cx="224" cy="80" rx="27" ry="19" fill="#3a3540"/><ellipse cx="202" cy="78" rx="13" ry="16" fill="#c9302c"/><ellipse cx="246" cy="78" rx="13" ry="16" fill="#c9302c"/>"""
save(__file__, ART)
