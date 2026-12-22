"""Fly agaric, grown and young: warted cap with visible gills, skirt ring, scaly bulb."""
from _card import save

CAP = "M84 150 C88 84 150 34 226 34 C302 34 356 84 360 148 C340 164 290 170 222 170 C154 170 104 164 84 150Z"
STEM = "M196 160 H248 C246 200 250 236 258 268 C264 292 250 306 222 306 C194 306 180 292 186 268 C194 236 198 200 196 160Z"
UNDER = "M96 154 C130 142 314 142 348 154 C336 178 280 188 222 188 C164 188 108 178 96 154Z"
warts = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})"/>' for x, y, rx, ry, a in [
    (222, 60, 15, 9, 0), (172, 72, 13, 9, -24), (272, 72, 13, 9, 22), (134, 104, 11, 9, -40), (204, 96, 14, 11, -6), (254, 104, 15, 11, 8),
    (312, 102, 11, 9, 40), (106, 136, 8, 8, 0), (164, 128, 13, 10, -14), (218, 138, 12, 8, 0), (286, 136, 13, 9, 10), (336, 136, 8, 8, 0), (196, 46, 6, 4, -10), (252, 47, 6, 4, 10)])
gills = "".join(f'<path d="M{222 + i * 4} 158 L{222 + i * 12.6:.0f} 190"/>' for i in range(-10, 11))
grass = "".join(f'<path d="M{x} 306 q{b} {-h * .6} {b * 1.6} {-h} q{-b * .2} {h * .6} 8 {h}Z"/>' for x, h, b in [
    (40, 34, -8), (54, 46, 4), (70, 28, 10), (268, 30, -8), (282, 44, 5), (384, 40, -7), (398, 52, 5), (412, 30, 10)])

ART = f"""
<path d="M0 304 C90 286 180 298 260 292 C330 286 390 296 448 300 V333 H0Z" fill="#7a5334"/>
<path d="M0 304 C90 286 180 298 260 292 C330 286 390 296 448 300 V310 C390 304 330 296 260 302 C180 308 90 296 0 314Z" fill="#5f8f3a"/>
<g fill="#6fa345">{grass}</g>
<clipPath id="stem"><path d="{STEM}"/></clipPath><clipPath id="under"><path d="{UNDER}"/></clipPath>
<path d="{STEM}" fill="#fbf5e6"/>
<path d="M232 160 H248 C246 200 250 236 258 268 C264 292 250 306 226 306 C244 280 238 220 232 160Z" fill="#e6dac0"/>
<path clip-path="url(#stem)" d="M182 262 q9 8 18 0 t18 0 t18 0 t18 0 M183 276 q10 8 20 0 t20 0 t20 0 t18 0 M188 290 q9 7 17 0 t17 0 t17 0 t17 0" fill="none" stroke="#d3c4a3" stroke-width="4" stroke-linecap="round"/>
<path d="{UNDER}" fill="#f6ecd4"/>
<g clip-path="url(#under)" stroke="#cdb98c" stroke-width="2.200" stroke-linecap="round">{gills}</g>
<path d="M194 190 C206 184 238 184 250 190 C258 204 264 216 270 226 C258 222 254 232 244 226 C236 234 228 226 222 232 C214 226 206 234 200 226 C190 232 184 222 174 226 C182 214 188 202 194 190Z" fill="#fffaf0"/>
<path d="M204 196 L196 222 M222 196 V226 M240 196 L248 222" stroke="#e0d3b5" stroke-width="2.200" stroke-linecap="round"/>
<path d="{CAP}" fill="#d8261f"/>
<path d="M84 150 C104 164 154 170 222 170 C290 170 340 164 360 148 C359 138 357 130 354 122 C330 146 280 154 222 154 C160 154 112 146 90 124 C87 132 85 140 84 150Z" fill="#b3170f" fill-opacity=".75"/>
<path d="M118 98 C134 70 160 54 184 47" fill="none" stroke="#f2685c" stroke-width="7" stroke-linecap="round"/>
<g fill="#b79f7c" fill-opacity=".45" transform="translate(1.500 3)">{warts}</g><g fill="#fffaf0">{warts}</g>
<path d="M322 246 H354 C354 262 358 274 362 284 C364 298 354 304 338 304 C322 304 312 298 314 284 C318 274 322 262 322 246Z" fill="#fbf5e6"/>
<path d="M316 280 q6 6 11 0 t11 0 t11 0 t12 0" fill="none" stroke="#d3c4a3" stroke-width="3.500" stroke-linecap="round"/>
<path d="M302 246 C300 214 318 196 338 196 C358 196 376 214 374 246 C366 256 310 256 302 246Z" fill="#d8261f"/>
<g fill="#fffaf0"><ellipse cx="338" cy="207" rx="8" ry="5"/><circle cx="320" cy="219" r="6"/><circle cx="356" cy="219" r="6"/><circle cx="338" cy="227" r="7"/><circle cx="313" cy="238" r="5"/><circle cx="363" cy="238" r="5"/><circle cx="350" cy="242" r="5"/><circle cx="326" cy="242" r="5"/></g>
"""
save(__file__, ART)
