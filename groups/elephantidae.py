"""African elephant: fan ear, two tusks, ringed trunk with a two-lipped tip."""
from _card import save, shaded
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

rings = "".join(f'<path d="M{x} {y} q{w / 2} 7 {w} 1"/>' for x, y, w in [
    (369, 158, 32), (373, 173, 29), (376, 188, 26), (377, 203, 25), (377, 218, 22), (375, 233, 21)])


def leg_folds(x, w, ys):
    return "".join(f'<path d="M{x} {y} q{w / 2} {5 + y % 3} {w} 0"/>' for y in ys)


def nails(*xs, fill="#e9dfd0"):
    return "".join(f'<path d="M{x} 295 a5.500 7 0 0 1 11 0Z" fill="{fill}"/>' for x in xs)


grass = "".join(f'<path d="M{x} 306 q{b} {-h * .6:.0f} {b * 1.6:.0f} {-h} q{-b * .2:.1f} {h * .6:.0f} 8 {h}Z"/>' for x, h, b in [
    (22, 30, -7), (36, 42, 4), (50, 26, 9), (398, 28, -8), (412, 42, 5), (426, 26, 8)])
line = 'fill="none" stroke="#5a5e65" stroke-width="2" stroke-linecap="round"'

ART = f"""
<path d="M0 302 C90 292 180 296 260 293 C330 290 390 296 448 299 V333 H0Z" fill="#8a6238"/>
<path d="M0 302 C90 292 180 296 260 293 C330 290 390 296 448 299 V309 C390 305 330 300 260 303 C180 306 90 302 0 312Z" fill="#c9a04e"/>
<g fill="#b98f3e">{grass}</g>
<path d="M60 124 C44 150 48 182 42 208" fill="none" stroke="#6c7077" stroke-width="7" stroke-linecap="round"/>
<path d="M43 200 l-9 32 M43 202 l-4 36 M43 202 l2 36 M43 200 l7 30" stroke="#2e3035" stroke-width="3" stroke-linecap="round"/>
{shaded("hf", HIND_FAR, *FAR, f'<g {line} stroke-opacity=".7">{leg_folds(146, 40, (246, 258))}</g>')}{nails(149, 161, 173, fill="#b8b0a6")}
{shaded("ff", FORE_FAR, *FAR, f'<g {line} stroke-opacity=".7">{leg_folds(290, 40, (246, 258))}</g>')}{nails(296, 308, 319, fill="#b8b0a6")}
{shaded("body", BODY, *GREY, f'''
  <path d="M96 218 C160 196 240 204 310 206 V230 H96Z" fill="#54575e" fill-opacity=".45"/>''')}
{shaded("hind", HIND, *GREY, f'''<g {line}>{leg_folds(86, 56, (246, 258))}<path d="M124 160 C134 178 134 200 126 220"/></g>''')}{nails(86, 99, 112, 125)}
{shaded("fore", FORE, *GREY, f'''<g {line}>{leg_folds(242, 56, (246, 258))}</g>''')}{nails(244, 257, 270, 283)}
<path d="M374 160 C386 186 406 198 430 188 C424 200 400 204 382 194 C370 186 364 174 362 164Z" fill="#cbbd9d"/>
{shaded("head", HEAD, *GREY, f'''<g {line}>{rings}</g>
  ''')}
<path d="M355 249 q5 -4 9 1 M356 262 q4 4 10 4" fill="none" stroke="#54575e" stroke-width="2.200" stroke-linecap="round"/>
<path d="M350 154 C356 190 386 214 426 204 C404 196 388 176 380 150Z" fill="#fffaf0"/>
<path d="M350 154 C356 190 386 214 426 204 C394 206 368 184 359 153Z" fill="#dccda9"/>
<path d="M344 146 C356 138 374 140 384 149 C378 164 358 168 348 160Z" fill="#94979c"/>
{shaded("ear", EAR, "#b3b5b8", "#888c92", "#5f636a", '''
  <path d="M312 76 C290 58 252 66 241 96 C234 120 246 146 259 164 C269 178 279 188 285 182 C294 168 308 154 315 134 C322 112 322 88 312 76Z" fill="#c08f92"/>
  <path d="M312 76 C290 58 252 66 241 96 C262 78 292 80 316 96 C318 88 316 80 312 76Z" fill="#a87679"/>
  <g fill="none" stroke="#99686d" stroke-width="2.200" stroke-linecap="round"><path d="M314 92 C292 96 268 112 256 134 M315 104 C300 114 286 130 280 150 M296 100 C280 114 268 132 266 152"/></g>''')}
<path d="M318 66 C330 84 330 118 322 144" fill="none" stroke="#c6c8ca" stroke-width="3" stroke-linecap="round"/>
<path d="M342 101 C346 92 360 92 366 102 C360 111 348 111 342 101Z" fill="#54575e"/><circle cx="355" cy="102" r="5" fill="#6a3f1e"/><circle cx="355.500" cy="102" r="3" fill="#140d08"/><circle cx="357" cy="100" r="1.400" fill="#fff"/>
<path d="M342 99 C347 91 360 91 366 100" {line}/>
"""
save(__file__, ART)
