"""African elephant: cracked skin, veined fan ear, two tusks, ringed trunk with a two-lipped tip."""
from math import sin
from random import Random

from _card import save, shaded

rnd = Random(5)  # fixed seed: the same card every run
GREY = ("#b3b5b8", "#94979c", "#6c7077")
FAR = ("#7b7f86", "#666a71", "#4f535a")

BODY = """M54 142 C56 96 100 72 146 80 C184 88 214 88 246 72 C280 56 312 70 328 110 C338 150 328 196 300 212
C270 224 240 224 212 220 C180 216 150 216 120 218 C80 214 52 190 54 142Z"""
HIND = """M58 146 C82 126 132 138 143 174 C150 204 139 226 138 248 L141 286 C142 292 139 295 134 295 H88
C84 295 81 291 82 286 L88 250 C84 226 60 206 56 176Z"""
FORE = """M236 168 C258 152 298 158 304 186 C306 214 296 232 294 252 L299 286 C300 292 297 295 292 295 H246
C242 295 239 291 240 286 L245 250 C240 226 230 196 236 168Z"""
HIND_FAR = "M138 180 C160 172 184 182 186 204 L182 250 L187 286 C188 292 185 294 181 294 H150 C146 294 143 291 144 286 L146 250Z"
FORE_FAR = "M292 160 C318 156 334 172 332 196 L326 250 L331 286 C332 292 329 294 325 294 H296 C292 294 289 291 290 286 L290 250Z"
HEAD = """M292 66 C318 40 366 46 384 76 C396 96 398 118 398 140 C400 178 402 214 394 244 C390 262 376 273 363 267
C355 262 354 252 361 248 C368 253 374 248 376 238 C380 212 376 186 366 166 C360 174 352 184 342 182 C334 180 330 172 322 170 C300 160 284 110 292 66Z"""
EAR = """M318 64 C290 42 240 54 226 92 C217 120 228 150 244 172 C248 184 256 188 262 198 C270 200 276 208 286 206
C294 202 296 190 304 184 C316 170 324 156 328 142 C336 116 336 82 318 64Z"""

# cracked skin: two families of wavy lines crossing each other, faint
net = "".join(f'<path d="M{x} 40 ' + " ".join(f'L{x + 7 * sin(y / 17 + x):.1f} {y}' for y in range(46, 300, 9)) + '"/>' for x in range(50, 410, 11))
net += "".join(f'<path d="M40 {y} ' + " ".join(f'L{x} {y + 4 * sin(x / 13 + y):.1f}' for x in range(48, 412, 9)) + '"/>' for y in range(52, 298, 10))
folds = "".join(f'<path d="M{x:.0f} {y:.0f} q{rnd.uniform(-9, -3):.0f} {rnd.uniform(10, 18):.0f} {rnd.uniform(-3, 5):.0f} {rnd.uniform(22, 36):.0f}"/>'
                for x, y in ((rnd.uniform(76, 236), rnd.uniform(92, 176)) for _ in range(30)))
rings = "".join(f'<path d="M{x} {y} q{w / 2} 7 {w} 1"/>' for x, y, w in [
    (366, 146, 34), (369, 155, 32), (371, 164, 30), (373, 173, 29), (375, 182, 27), (376, 191, 26), (377, 200, 25), (377, 209, 24), (377, 218, 22),
    (376, 227, 22), (375, 236, 21), (373, 245, 21), (369, 252, 20)])


def leg_folds(x, w, ys):
    return "".join(f'<path d="M{x} {y} q{w / 2} {5 + y % 3} {w} 0"/>' for y in ys)


def nails(*xs, fill="#e9dfd0"):
    return "".join(f'<path d="M{x} 295 a5.500 7 0 0 1 11 0Z" fill="{fill}"/>' for x in xs)


grass = "".join(f'<path d="M{x} {y} q{b} {-h * .6:.0f} {b * 1.7:.0f} {-h} q{-b * .2:.1f} {h * .6:.0f} 5 {h}Z"/>' for x, y, h, b in
                ((rnd.uniform(-5, 448), rnd.uniform(302, 326), rnd.uniform(14, 30), rnd.uniform(-7, 7)) for _ in range(70)))
skin = f'<g fill="none" stroke="#3f4248" stroke-opacity=".13" stroke-width="1.100">{net}</g>'
line = 'fill="none" stroke="#5a5e65" stroke-width="2" stroke-linecap="round"'

ART = f"""
<circle cx="70" cy="66" r="26" fill="#f7c98f" fill-opacity=".7"/>
<g fill="#dba9b0"><path d="M392 270 C394 236 396 210 392 180 L399 180 C404 210 402 240 404 270Z"/><path d="M396 200 L424 172 L428 175 L400 208Z"/>
  <path d="M340 176 C344 158 372 152 396 154 C424 150 452 156 460 172 C440 182 420 178 400 182 C380 178 358 186 340 176Z"/><path d="M372 150 C384 138 420 136 436 150Z"/></g>
<path d="M0 262 C90 250 180 262 270 256 C340 252 400 258 448 254 V333 H0Z" fill="#edcfa6"/><path d="M0 288 C120 278 320 284 448 284 V333 H0Z" fill="#dcb47c"/>
<ellipse cx="212" cy="297" rx="160" ry="9" fill="#b58a55"/>
<path d="M60 124 C44 150 48 182 42 208" fill="none" stroke="#6c7077" stroke-width="7" stroke-linecap="round"/>
<path d="M43 200 l-9 32 M43 202 l-4 36 M43 202 l2 36 M43 200 l7 30" stroke="#2e3035" stroke-width="3" stroke-linecap="round"/>
{shaded("hf", HIND_FAR, *FAR, skin + f'<g {line} stroke-opacity=".7">{leg_folds(146, 40, (232, 242, 252, 262))}</g>')}{nails(149, 161, 173, fill="#b8b0a6")}
{shaded("ff", FORE_FAR, *FAR, skin + f'<g {line} stroke-opacity=".7">{leg_folds(290, 40, (232, 242, 252, 262))}</g>')}{nails(296, 308, 319, fill="#b8b0a6")}
{shaded("body", BODY, *GREY, f'''{skin}<g {line} stroke-opacity=".55">{folds}</g>
  <path d="M96 218 C160 196 240 204 310 206 V230 H96Z" fill="#54575e" fill-opacity=".45"/>''')}
{shaded("hind", HIND, *GREY, f'''{skin}<g {line}>{leg_folds(86, 56, (236, 243, 252, 268, 276))}<path d="M124 160 C134 178 134 200 126 220 M110 214 q14 8 28 0 M66 168 q6 22 22 36"/></g>''')}{nails(86, 99, 112, 125)}
{shaded("fore", FORE, *GREY, f'''{skin}<g {line}>{leg_folds(242, 56, (226, 234, 243, 252, 268, 276))}<path d="M250 180 C246 196 248 208 254 218 M284 206 q-10 10 -26 8"/></g>''')}{nails(244, 257, 270, 283)}
<path d="M374 160 C386 186 406 198 430 188 C424 200 400 204 382 194 C370 186 364 174 362 164Z" fill="#cbbd9d"/>
{shaded("head", HEAD, *GREY, f'''{skin}<g {line}>{rings}</g>
  <path d="M352 118 C346 132 346 146 352 156" fill="none" stroke="#54575e" stroke-width="3.500" stroke-linecap="round"/>
  <path d="M326 62 q24 -12 44 6 M330 70 q20 -9 36 5 M366 112 q12 -4 24 0 M368 122 q12 -4 25 0 M368 132 q12 -3 26 1" {line}/>''')}
<path d="M355 249 q5 -4 9 1 M356 262 q4 4 10 4" fill="none" stroke="#54575e" stroke-width="2.200" stroke-linecap="round"/>
<path d="M350 154 C356 190 386 214 426 204 C404 196 388 176 380 150Z" fill="#fffaf0"/>
<path d="M350 154 C356 190 386 214 426 204 C394 206 368 184 359 153Z" fill="#dccda9"/><path d="M364 178 q8 4 18 -4 M372 188 q8 2 15 -4" fill="none" stroke="#cbb98f" stroke-width="1.600"/>
<path d="M344 146 C356 138 374 140 384 149 C378 164 358 168 348 160Z" fill="#94979c"/><path d="M349 159 q14 6 32 -6 M350 151 q14 5 30 -3" {line}/>
{shaded("ear", EAR, "#b3b5b8", "#888c92", "#5f636a", skin + '''
  <path d="M312 76 C290 58 252 66 241 96 C234 120 246 146 259 164 C269 178 279 188 285 182 C294 168 308 154 315 134 C322 112 322 88 312 76Z" fill="#c08f92"/>
  <path d="M312 76 C290 58 252 66 241 96 C262 78 292 80 316 96 C318 88 316 80 312 76Z" fill="#a87679"/>
  <g fill="none" stroke="#99686d" stroke-width="2.200" stroke-linecap="round"><path d="M314 92 C292 96 268 112 256 134 M292 98 C280 100 262 102 250 112 M280 108 C272 122 266 138 266 156 M315 104 C300 114 286 130 280 150 M302 114 C300 130 294 146 286 162 M268 122 L252 124 M273 134 L260 146 M290 134 L278 166"/></g>''')}
<path d="M318 66 C330 84 330 118 322 144" fill="none" stroke="#c6c8ca" stroke-width="3" stroke-linecap="round"/>
<path d="M342 101 C346 92 360 92 366 102 C360 111 348 111 342 101Z" fill="#54575e"/><circle cx="355" cy="102" r="5" fill="#6a3f1e"/><circle cx="355.500" cy="102" r="3" fill="#140d08"/><circle cx="357" cy="100" r="1.400" fill="#fff"/>
<path d="M342 99 C347 91 360 91 366 100 M341 94 q12 -10 25 -1 M344 112 q10 6 20 0 M346 117 q8 4 16 0" {line}/>
<path d="M360 94 l5 -5 M364 97 l6 -3 M355 93 l2 -6" stroke="#2e3035" stroke-width="1.600" stroke-linecap="round"/>
<g fill="#b98f4e">{grass}</g>
"""
save(__file__, ART)
