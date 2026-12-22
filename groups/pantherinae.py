"""Tiger walking: low-slung head, heavy shoulders, stripes clipped to the body, ringed tail."""
from _card import save

TORSO = """M92 142 C98 112 134 102 176 108 C216 114 246 106 278 96 C304 88 334 92 346 112 C356 134 350 166 332 186
C312 204 280 200 252 200 C222 200 200 192 176 196 C146 204 112 206 98 184 C90 170 90 156 92 142Z"""
HIND = """M96 140 C120 124 160 134 166 166 C168 192 148 210 138 226 L134 252 L140 276 C150 280 154 286 152 293 H112
C108 286 112 280 114 274 L104 250 C104 234 112 226 110 214 C98 196 88 162 96 140Z"""
FORE = """M284 128 C308 116 336 134 336 164 C336 192 324 210 322 232 L322 274 C332 279 336 286 334 293 H294
C290 286 294 280 296 274 L290 232 C290 212 280 196 276 176 C272 156 272 138 284 128Z"""


def stripe(x, y, length, lean=0, w=5):
    """A tapered stripe hanging from (x, y); a negative length rises from the belly."""
    return (f'<path d="M{x - w} {y} Q{x - w + lean * .3} {y + length * .5} {x + lean} {y + length} '
            f'Q{x + w + lean * .6} {y + length * .5} {x + w} {y}Z"/>')


back = "".join(stripe(x, y, h, -9) for x, y, h in [
    (128, 100, 46), (150, 100, 56), (172, 103, 48), (194, 106, 60), (216, 106, 50), (238, 102, 62), (260, 98, 50), (338, 100, 40)])
belly = "".join(stripe(x, 204, -h, 8, 4) for x, h in [(180, 34), (202, 42), (226, 36), (250, 44), (270, 30)])
hind = "".join(f'<path d="M{x} {y} q18 {-3} 32 8 q-16 -1 -32 0Z"/>' for x, y in [(90, 150), (92, 166), (98, 182), (104, 198), (106, 216), (102, 234)])
fore = "".join(f'<path d="M{x} {y} q-18 {-3} -32 8 q16 -1 32 0Z"/>' for x, y in [(338, 150), (337, 167), (334, 184), (330, 202), (326, 220), (324, 240)])

ART = f"""
<ellipse cx="228" cy="294" rx="168" ry="9" fill="#e7bfcb"/>
<g fill="#c26a1c">
  <path d="M136 166 C168 172 190 190 186 214 L180 240 L192 274 C202 279 206 286 204 293 H168 C164 286 168 280 170 275 L154 242 L150 206Z"/>
  <path d="M306 168 C336 170 354 190 356 212 L368 244 L380 274 C392 279 396 286 394 293 H356 C352 287 354 281 357 276 L338 246 L322 214Z"/>
</g>
<path d="M102 134 C66 140 58 176 52 208 C48 234 34 244 22 232" fill="none" stroke="#e8872b" stroke-width="15" stroke-linecap="round"/>
<path d="M102 134 C66 140 58 176 52 208 C48 234 34 244 22 232" fill="none" stroke="#2a1d16" stroke-width="15.500" stroke-dasharray="6 15" stroke-dashoffset="-14"/>
<circle cx="23" cy="233" r="7.700" fill="#2a1d16"/>
<clipPath id="t"><path d="{TORSO}"/></clipPath><clipPath id="h"><path d="{HIND}"/></clipPath><clipPath id="f"><path d="{FORE}"/></clipPath>
<path d="{TORSO}" fill="#e8872b"/>
<g clip-path="url(#t)"><path d="M150 206 C190 176 250 178 300 190 V220 H150Z" fill="#fdf1e2"/><g fill="#2a1d16">{back}{belly}</g></g>
<path d="{HIND}" fill="#e8872b"/><g clip-path="url(#h)" fill="#2a1d16">{hind}</g>
<path d="{FORE}" fill="#e8872b"/><g clip-path="url(#f)" fill="#2a1d16">{fore}</g>
<path d="M124 293 v-7 M134 293 v-7 M144 293 v-7 M306 293 v-7 M316 293 v-7 M326 293 v-7" stroke="#8a4a14" stroke-width="2" stroke-linecap="round"/>
<path d="M328 96 C320 74 330 58 346 61 C358 64 364 74 362 86Z" fill="#2a1d16"/><path d="M334 94 C328 78 336 67 346 70 C353 73 356 80 355 88Z" fill="#fdf1e2"/>
<path d="M322 118 C318 88 344 68 372 72 C390 75 400 86 406 97 C418 101 428 108 428 118 C428 130 418 138 404 140
  C394 154 370 160 350 154 C334 148 324 136 322 118Z" fill="#e8872b"/>
<path d="M384 116 C396 106 420 104 428 118 C428 130 418 138 404 140 C394 154 372 160 354 154 C372 148 376 132 384 116Z" fill="#fdf1e2"/>
<path d="M380 84 C390 82 398 88 400 95 C392 96 384 93 380 84Z" fill="#fdf1e2"/>
<g fill="#2a1d16">
  <path d="M362 73 q6 9 3 18 q-8 -7 -9 -17Z M375 73 q5 6 4 13 q-7 -4 -9 -13Z M348 76 q6 10 4 20 q-9 -7 -10 -16Z"/>
  <path d="M322 112 q18 -3 30 6 q-16 -1 -30 2Z M325 130 q18 -6 32 0 q-16 2 -30 7Z M336 146 q16 -9 30 -6 q-12 6 -24 11Z"/>
</g>
<path d="M382 99 C388 92 396 94 399 101 C393 105 386 104 382 99Z" fill="#f5c53d"/><circle cx="391.500" cy="99" r="3.200" fill="#1b1310"/>
<path d="M382 99 C388 92 396 94 399 101" fill="none" stroke="#2a1d16" stroke-width="2.600" stroke-linecap="round"/>
<path d="M418 102 C426 102 431 108 429 114 C423 116 417 112 415 106Z" fill="#d9687a"/>
<path d="M426 115 C423 124 412 129 400 126" fill="none" stroke="#2a1d16" stroke-width="2.400" stroke-linecap="round"/>
<g fill="#2a1d16"><circle cx="404" cy="114" r="1.400"/><circle cx="410" cy="118" r="1.400"/><circle cx="402" cy="120" r="1.400"/></g>
<path d="M408 116 L386 122 M409 119 L390 131" stroke="#fff" stroke-width="1.200"/>
"""
save(__file__, ART)
