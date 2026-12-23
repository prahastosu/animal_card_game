"""Golden eagle soaring, seen from below: slotted primaries, banded tail, golden nape."""
from math import cos, radians, sin

from _card import save


def feather(x, y, angle, length, width, fill):
    """One rounded feather rooted at (x, y); 0 degrees points down, positive swings outward (right)."""
    return (f'<path transform="translate({x:.1f} {y:.1f}) rotate({-angle:.1f})" fill="{fill}" '
            f'd="M{-width * .4:.1f} 0 L{-width / 2:.1f} {length * .75:.1f} Q{-width * .4:.1f} {length} 0 {length} '
            f'Q{width / 2:.1f} {length * .95:.1f} {width / 2:.1f} {length * .7:.1f} L{width * .4:.1f} 0Z"/>')


# right wing; the left one is its mirror image
primaries = "".join(feather(372 - i * 3, 92 + i * 5, 128 - i * 14, 74 + 26 * sin(radians(30 + i * 20)), 15, "#33231a" if i % 2 else "#402c20")
                    for i in range(7))
secondaries = "".join(feather(346 - i * 11, 112 + i * 1.5, 26 - i * 2.4, 66 - abs(i - 6) * .8, 15, "#5b4030" if i % 2 else "#4d3527")
                      for i in range(10))
coverts = "".join(feather(362 - i * 11, 100 + 2 * cos(i), 26 - i * 2, 36, 14, "#8a6242" if i % 2 else "#7a5538") for i in range(12))
tail = "".join(feather(224 + a * .5, 200, a, 92 - abs(a) * .3, 17, "#d9cbb4") for a in (-24, 24, -16, 16, -8, 8, 0))
tips = "".join(f'<g transform="translate({224 + a * .5} 200) rotate({-a})"><path d="M-8.500 66 H8.500 V80 Q6 {93 - abs(a) * .3} 0 {93 - abs(a) * .3} Q-6 {93 - abs(a) * .3} -8.500 80Z" fill="#33231a"/></g>'
               for a in (-24, 24, -16, 16, -8, 8, 0))

ART = f"""<g transform="translate(29 26) scale(.87)">
<g id="w">
  {primaries}{secondaries}{coverts}
  <path d="M232 104 C262 78 300 66 336 66 C358 66 378 76 384 92 C382 104 370 110 356 110 C318 108 280 118 236 140Z" fill="#6b4830"/>
  <path d="M236 104 C264 82 300 71 336 71 C354 71 370 78 378 88 C340 80 290 90 240 118Z" fill="#a37747"/>
</g>
<use href="#w" transform="matrix(-1 0 0 1 448 0)"/>
{tail}{tips}
<path d="M224 74 C250 78 258 112 254 146 C250 182 240 210 224 220 C208 210 198 182 194 146 C190 112 198 78 224 74Z" fill="#6b4830"/>
<g fill="none" stroke="#8a6242" stroke-width="3" stroke-linecap="round">
  <path d="M208 120 q5 7 10 0 M230 120 q5 7 10 0 M219 134 q5 7 10 0 M206 148 q5 7 10 0 M232 148 q5 7 10 0 M219 162 q5 7 10 0 M211 176 q5 7 10 0 M228 176 q5 7 10 0"/>
</g>
<g id="foot"><path d="M236 184 C246 188 248 200 243 208 L234 206 C230 198 230 190 236 184Z" fill="#a37747"/>
  <path d="M236 206 l-3 14 M239 206 l1 16 M242 206 l5 13" stroke="#f2bd2c" stroke-width="4.500" stroke-linecap="round"/>
  <path d="M233 219 l-1 6 M240 221 l0 6 M247 218 l2 6" stroke="#221813" stroke-width="2.600" stroke-linecap="round"/></g>
<use href="#foot" transform="matrix(-1 0 0 1 448 0)"/>
<path d="M203 92 C200 66 208 44 228 42 C246 42 254 56 252 70 C250 84 246 90 244 96 C230 106 214 104 203 92Z" fill="#c78f45"/>
<path d="M206 84 l8 14 l5 -12 l7 14 l6 -13 l8 10 l4 -14" fill="none" stroke="#a37747" stroke-width="3" stroke-linejoin="round"/>
<path d="M244 47 C258 44 270 52 270 68 C264 64 256 65 249 66Z" fill="#3b3a3d"/><path d="M242 46 C250 44 255 48 255 54 C254 60 251 64 247 66 L240 60Z" fill="#f2bd2c"/>
<circle cx="236" cy="56" r="4.600" fill="#f7d774"/><circle cx="237" cy="56" r="2.600" fill="#1c1411"/>
<path d="M229 51 L243 52" stroke="#6b4830" stroke-width="3" stroke-linecap="round"/>
</g>"""
save(__file__, ART)
