"""Beetroot pulled from the soil, blushing with the red pigment this family uses instead of the usual one."""
from _plant import *

R = "#c9305c"
lf = lambda x, y, r, L, c, b=0: at(x, y, r, line(f"M0 0 Q{b * .3:.0f} {-L * .3:.0f} {b * .5:.0f} {-L * .45:.0f}", 9, R) + foliage(b * .5, -L * .4, b * .3, L * .7, L * .34, c, "egg", 4, 7, rib=R))
beet = shaded("beet", "M196 170 C246 158 304 170 312 214 C314 256 276 278 244 286 C230 296 228 316 222 338 C216 316 212 296 200 286 C168 278 132 256 134 214 C138 176 160 164 196 170Z", *fur("#8f1f4c"), line("M150 226 q20 10 40 4 M252 246 q20 -2 34 -14 M206 290 q12 6 24 -2", 4, "#6a1438") + shine("M156 208 C160 192 174 184 190 182", 9, .35))
top = "M0 250 C60 238 100 256 140 262 C200 286 260 286 310 256 C350 240 410 246 448 250"
sl = lambda x, y, s: at(x, y, -10, '<ellipse rx="44" ry="26" fill="#6a1438"/><ellipse cy="-5" rx="44" ry="26" fill="#b8305c"/>' + "".join(f'<ellipse cy="-5" rx="{r}" ry="{r * .58:.0f}" fill="none" stroke="#e88aa8" stroke-width="3.500"/>' for r in (34, 22, 10)), s)
ART = f"""{close("#dfe9d3", "#eff5e8")}{lf(204, 176, -48, 170, "#4f8f42", -20)}{lf(240, 176, 48, 170, "#4f8f42", 20)}{lf(212, 174, -20, 190, "#5f9c45", -12)}{lf(234, 174, 22, 186, "#5f9c45", 12)}{lf(222, 178, 0, 200, "#6fae4c")}{beet}<path d="{top} V333 H0Z" fill="#7a5a40"/><path d="{top}" fill="none" stroke="#96714c" stroke-width="7"/>{sl(384, 270, 1.05)}{sl(352, 300, .95)}<g fill="#5f452f"><ellipse cx="60" cy="290" rx="12" ry="6"/><ellipse cx="130" cy="312" rx="10" ry="5"/><ellipse cx="266" cy="312" rx="10" ry="5"/></g>"""
save(__file__, ART)
