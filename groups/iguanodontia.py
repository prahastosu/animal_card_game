"""Iguanodon on all fours: horse-like snout with a toothless beak, pebbled skin, stiff tail, thumb spike.

Extinct groups are drawn colourless, in fossil grey-brown.
"""
from random import Random

from _card import save, shaded

rnd = Random(3)  # fixed seed: the same card every run
STONE = ("#c2b9a4", "#a39982", "#766d59")
FAR = ("#857b67", "#70675a", "#554d40")

BODY = """M8 152 C70 146 118 122 168 106 C206 94 246 96 284 112 C306 120 322 112 336 94
C346 78 362 70 380 74 C394 77 404 88 416 98 L431 109 C437 115 435 124 428 128 L420 131 C408 133 396 134 386 136
C372 146 362 164 346 184 C330 204 296 214 262 214 C226 215 196 208 172 192 C124 174 60 162 8 152Z"""
HIND = """M164 130 C194 106 238 120 242 162 C244 190 224 206 212 224 C206 234 202 242 204 252 L209 278
C222 282 233 287 235 297 H183 C180 291 182 285 185 279 L177 252 C174 232 178 218 172 204 C158 182 148 148 164 130Z"""
FORE = """M284 144 C306 136 324 154 324 178 C324 196 315 208 313 222 L311 250 L315 277 C322 283 327 289 327 297 H291
C289 290 291 284 293 278 L288 250 C288 232 290 218 286 206 C278 188 268 158 284 144Z"""
HIND_FAR = """M204 160 C238 164 252 196 242 222 C236 234 232 242 234 252 L240 278 C252 283 260 289 261 297 H214
C211 290 212 284 213 278 L206 248 L202 206Z"""
FORE_FAR = """M316 166 C340 174 348 198 344 220 L347 252 L352 279 C359 284 364 290 364 297 H332 C329 290 330 284 331 278 L324 250 L312 210Z"""

pebbles = "".join(
    f'<ellipse cx="{x + (row % 2) * 4 + rnd.uniform(-1, 1):.1f}" cy="{y + rnd.uniform(-1, 1):.1f}" rx="{rnd.uniform(1.6, 3.2):.1f}" ry="{rnd.uniform(1.3, 2.3):.1f}"/>'
    for row, y in enumerate(range(72, 298, 6)) for x in range(8, 440, 8))
knobs = "".join(f'<circle cx="{rnd.uniform(130, 340):.1f}" cy="{rnd.uniform(118, 184):.1f}" r="{rnd.uniform(2.4, 4):.1f}"/>' for _ in range(34))
bands = "".join(
    f'<path d="M{x - 7} {y - 6} C{x - 4} {y + h * .4:.0f} {x - 16} {y + h * .7:.0f} {x - 15} {y + h} C{x - 4} {y + h * .8:.0f} {x + 9} {y + h * .4:.0f} {x + 8} {y - 6}Z"/>'
    for x, y, h in [(40, 146, 20), (62, 141, 24), (86, 133, 32), (112, 124, 40), (139, 113, 50), (166, 104, 52), (194, 97, 48), (222, 95, 54),
                    (250, 98, 58), (276, 107, 52), (302, 116, 44), (324, 106, 38), (342, 86, 34)])
# low frill of soft spines down the midline
frill = "".join(f'<path d="M{x - 4} {y + 4} L{x - 5} {y - 6} L{x + 5} {y + 3}Z"/>' for x, y in
                [(30, 149), (42, 147), (54, 144), (66, 141), (78, 137), (90, 133), (102, 129), (114, 124), (126, 120), (138, 115), (150, 111), (162, 107),
                 (174, 103), (186, 100), (198, 98), (210, 96), (222, 96), (234, 96), (246, 98), (258, 101), (270, 105), (282, 110), (294, 113), (306, 114),
                 (317, 109), (327, 102), (335, 92), (343, 83), (353, 76)])


def horsetail(x, h):
    """A pale background horsetail: jointed stem with whorls of needles."""
    return (f'<path d="M{x} 298 V{298 - h}" stroke-width="5"/>'
            + "".join(f'<path d="M{x - 17 + i * 1.3:.0f} {285 - i * 17} L{x} {293 - i * 17} L{x + 17 - i * 1.3:.0f} {285 - i * 17} M{x - 11 + i:.0f} {279 - i * 17} L{x} {293 - i * 17} L{x + 11 - i:.0f} {279 - i * 17}" stroke-width="2"/>'
                      for i in range(h // 17)))


def fern(x, y, s):
    fronds = ""
    for a in (-66, -38, -12, 14, 42, 68):
        leaves = "".join(f'<path d="M0 {-i * 5} l{8 - i * .7:.1f} -4 M0 {-i * 5} l{-8 + i * .7:.1f} -4"/>' for i in range(1, 9))
        fronds += f'<g transform="rotate({a})"><path d="M0 0 V-46"/>{leaves}</g>'
    return f'<g transform="translate({x} {y}) scale({s})" stroke-width="2.400">{fronds}</g>'


skin = f'<g fill="#4a4336" fill-opacity=".22">{pebbles}</g>'

ART = f"""
<g fill="none" stroke="#e0dcd3" stroke-linecap="round">{horsetail(54, 190)}{horsetail(88, 130)}{horsetail(24, 118)}{horsetail(408, 150)}{horsetail(432, 98)}</g>
<path d="M0 296 C120 286 300 290 448 294 V333 H0Z" fill="#dbd5c9"/>
<ellipse cx="256" cy="299" rx="132" ry="8" fill="#c2baab"/>
<g fill="#cbc4b6"><ellipse cx="60" cy="316" rx="20" ry="4"/><ellipse cx="200" cy="322" rx="26" ry="4"/><ellipse cx="380" cy="318" rx="22" ry="4"/></g>
{shaded("hf", HIND_FAR, *FAR, skin)}{shaded("ff", FORE_FAR, *FAR, skin)}
<g fill="#2f2a1e"><path d="M226 297 a5 6 0 0 1 10 0Z M238 297 a5 6 0 0 1 10 0Z M250 297 a5 6 0 0 1 10 0Z M338 297 a4 6 0 0 1 9 0Z M351 297 a4 6 0 0 1 9 0Z"/></g>
<g fill="#776c57">{frill}</g>
{shaded("body", BODY, *STONE, f'''
  <g fill="#776c57" fill-opacity=".85">{bands}</g>
  <path d="M8 156 C90 166 150 184 200 190 C270 198 322 180 350 150 C362 134 376 127 394 126 L440 120 V230 H8Z" fill="#d6cdb9"/>
  <path d="M8 158 C100 176 160 200 220 206 C280 210 330 196 356 164 L372 146 L380 160 L330 230 H60Z" fill="#b7ad97"/>
  {skin}<g fill="#cfc7b4" fill-opacity=".7">{knobs}</g>
  <path d="M334 108 C342 124 346 138 340 156 M322 116 C330 134 332 150 326 168 M350 122 C356 132 356 142 352 150" fill="none" stroke="#5f5747" stroke-width="2.200" stroke-linecap="round"/>
  <path d="M248 128 C262 144 266 168 258 194 M262 126 C276 142 279 164 273 184" fill="none" stroke="#5f5747" stroke-opacity=".5" stroke-width="2.200" stroke-linecap="round"/>''')}
{shaded("hind", HIND, *STONE, f'''{skin}
  <path d="M166 142 q34 -8 62 8 q-30 -4 -60 6Z M168 164 q34 -8 66 8 q-32 -4 -62 6Z M176 186 q26 -6 48 6 q-24 -2 -44 4Z" fill="#776c57" fill-opacity=".8"/>
  <path d="M182 200 C196 206 208 204 218 194 M178 226 q14 6 28 2 M177 236 q12 5 25 2 M180 262 q12 5 24 1 M183 270 q12 5 24 1" fill="none" stroke="#5f5747" stroke-width="2.200" stroke-linecap="round"/>''')}
{shaded("fore", FORE, *STONE, f'''{skin}
  <path d="M284 160 q20 -6 38 6 q-20 -2 -36 5Z M284 180 q20 -6 38 6 q-20 -2 -34 5Z" fill="#776c57" fill-opacity=".8"/>
  <path d="M288 206 q12 7 26 2 M290 226 q10 5 22 1 M289 234 q10 5 22 1 M291 264 q10 4 21 0" fill="none" stroke="#5f5747" stroke-width="2.200" stroke-linecap="round"/>''')}
<path d="M309 266 C319 264 328 256 335 236 C344 256 334 276 313 281Z" fill="#ddd5c4"/><path d="M314 278 C330 272 338 258 335 236 C344 256 334 276 313 281Z" fill="#aaa08b"/>
<g fill="#2f2a1e"><path d="M186 297 a6 8 0 0 1 12 0Z M202 297 a6 8 0 0 1 12 0Z M219 297 a6 8 0 0 1 12 0Z M294 297 a5 7 0 0 1 10 0Z M309 297 a5 7 0 0 1 10 0Z"/></g>
<path d="M414 96 L431 108 C438 115 436 124 428 128 L413 131 C418 122 419 108 414 96Z" fill="#4a4336"/>
<path d="M416 100 L429 109 C432 112 433 115 432 118 C426 112 421 106 416 100Z" fill="#857b67"/>
<path d="M417 119 l3 3 l3 -4 l3 4 l3 -4 l3 3" fill="none" stroke="#857b67" stroke-width="1.600"/>
<path d="M417 119 C402 121 388 119 376 111" fill="none" stroke="#4a4336" stroke-width="2.600" stroke-linecap="round"/>
<path d="M372 104 q-6 8 0 16 M366 108 q-5 7 0 13" fill="none" stroke="#5f5747" stroke-width="2" stroke-linecap="round"/>
<ellipse cx="407" cy="100" rx="4" ry="2.600" transform="rotate(30 407 100)" fill="#2f2a1e"/>
<path d="M364 91 C368 80 384 80 390 92 C384 101 370 101 364 91Z" fill="#766d59"/>
<circle cx="377" cy="91" r="6.600" fill="#e2dac8"/><ellipse cx="378" cy="91" rx="2.800" ry="4.800" fill="#17130d"/><circle cx="379.500" cy="88.500" r="1.600" fill="#fff"/>
<path d="M364 88 C370 80 382 79 390 88" fill="none" stroke="#4a4336" stroke-width="3" stroke-linecap="round"/>
<g fill="none" stroke="#a69e8d" stroke-linecap="round">{fern(118, 312, .9)}{fern(404, 314, 1)}</g><g fill="none" stroke="#b9b2a2" stroke-linecap="round">{fern(30, 322, 1)}{fern(436, 324, .8)}</g>
"""
save(__file__, ART)
