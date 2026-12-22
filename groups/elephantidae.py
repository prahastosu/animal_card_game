"""African elephant: fan ear, sway back, wrinkled trunk with a two-lipped tip, tusks."""
from _card import save

wrinkles = "".join(f'<path d="M{x} {y} q{w * .4:.1f} 4 {w * .8:.1f} 0"/>' for x, y, w in [
    (374, 150, 24), (376, 163, 22), (378, 176, 21), (379, 189, 19), (379, 202, 18), (378, 215, 17), (377, 228, 16), (376, 241, 15)])
toes = "".join(f'<path d="M{x} 294 a5 6 0 0 1 10 0Z"/>' for x in (92, 104, 116, 250, 262, 274))

ART = f"""
<ellipse cx="214" cy="295" rx="176" ry="10" fill="#e7bfcb"/>
<g fill="#6b7078">
  <path d="M140 190 H184 L182 250 L186 294 H146 L144 250Z"/>
  <path d="M286 150 H312 C322 160 328 174 328 190 L324 250 L328 294 H288 L288 250Z"/>
</g>
<path d="M58 126 C44 150 46 182 42 206" fill="none" stroke="#7d828b" stroke-width="6" stroke-linecap="round"/>
<path d="M42 200 C34 214 36 226 40 232 C48 226 50 212 45 200Z" fill="#3e4147"/>
<path d="M54 142 C56 96 100 72 146 80 C184 88 214 88 246 72 C270 58 292 56 308 62 L324 166 C318 206 250 222 212 218
  C180 214 160 210 140 214 L136 250 L138 294 H84 L88 250 C82 220 52 196 54 142Z" fill="#92979f"/>
<path d="M238 180 H296 L290 250 L294 294 H242 L246 250Z" fill="#92979f"/>
<path d="M296 60 C324 42 366 48 384 76 C396 96 398 118 398 140 C400 178 402 214 394 244 C390 262 376 272 364 266
  C356 262 354 252 360 248 C368 252 374 248 376 238 C380 212 376 186 368 164 C352 170 332 166 320 152Z" fill="#92979f"/>
<g fill="none" stroke="#7d828b" stroke-width="2.200" stroke-linecap="round">{wrinkles}</g>
<path d="M352 150 C360 184 390 204 424 190 C402 186 384 170 376 146Z" fill="#fffaf0"/>
<path d="M352 150 C360 184 390 204 424 190 C396 194 370 176 360 149Z" fill="#e5dac3"/>
<path d="M346 144 C358 138 372 140 380 148 C372 160 356 162 348 156Z" fill="#92979f"/>
<path d="M316 66 C286 44 238 56 226 92 C218 122 232 152 250 176 C262 194 280 208 288 200 C300 186 318 168 326 144 C334 116 334 84 316 66Z" fill="#7d828b"/>
<path d="M312 76 C288 60 250 68 240 96 C234 120 246 146 260 166 C270 180 280 188 284 182 C294 168 308 154 315 134 C322 112 322 88 312 76Z" fill="#b58d94"/>
<path d="M312 84 C290 92 270 112 262 140 M314 100 C298 110 286 128 280 152" fill="none" stroke="#9c7279" stroke-width="2.400" stroke-linecap="round"/>
<path d="M342 98 q9 -8 20 -2" fill="none" stroke="#6b7078" stroke-width="3" stroke-linecap="round"/>
<circle cx="353" cy="105" r="5.500" fill="#2b2523"/><circle cx="355" cy="103" r="1.600" fill="#fff"/>
<path d="M92 250 q18 6 40 0 M250 244 q18 6 38 0 M250 252 q18 6 38 0" fill="none" stroke="#7d828b" stroke-width="2.200" stroke-linecap="round"/>
<g fill="#e9e2dc">{toes}</g>
"""
save(__file__, ART)
