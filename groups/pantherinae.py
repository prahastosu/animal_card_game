"""Tiger stalking through grass: split stripes, brushed fur, white underside and ruff, ringed tail."""
from random import Random

from _card import save, shaded

rnd = Random(11)  # fixed seed: the same card every run
FUR = ("#f6a94e", "#e88429", "#c4621a")
FAR = ("#cf7626", "#b8621b", "#8f4812")
INK = "#24170f"

TORSO = """M92 142 C98 112 134 102 176 108 C216 114 246 106 278 96 C304 88 334 92 346 112 C356 134 350 166 332 186
C312 204 280 202 252 204 C222 206 200 198 176 200 C146 206 112 206 98 184 C90 170 90 156 92 142Z"""
HIND = """M96 140 C120 124 160 134 166 166 C168 192 148 210 138 226 C132 236 132 244 134 254 L140 276 C150 279 156 286 154 295 H112
C107 288 110 280 114 274 L104 250 C104 234 112 226 110 214 C98 196 88 162 96 140Z"""
FORE = """M284 128 C308 116 336 134 336 164 C336 192 324 210 322 232 L322 274 C332 278 338 286 336 295 H294
C289 288 292 280 296 274 L290 232 C290 212 280 196 276 176 C272 156 272 138 284 128Z"""
HIND_FAR = "M136 166 C168 172 190 190 186 214 C182 226 178 234 180 242 L192 274 C202 278 208 285 206 294 H167 C162 287 166 280 170 275 L154 242 L150 206Z"
FORE_FAR = "M306 168 C336 170 354 190 356 212 L368 244 L380 274 C392 278 398 285 396 294 H355 C350 287 354 280 357 276 L338 246 L322 214Z"
HEAD = """M320 120 C314 90 340 66 370 70 C389 73 400 84 406 96 C418 100 429 108 429 119 C429 131 418 139 404 141
C396 150 384 158 372 158 L364 168 L356 158 L344 166 L340 154 L328 156 L330 144 L318 142 L324 132Z"""


def stripe(x, y, length, lean=0, w=5.5, split=True):
    """A tapered stripe from (x, y); most have a slit of fur down the middle. Negative length rises from the belly."""
    def lens(w, y0, y1, fill):
        return (f'<path d="M{x - w:.1f} {y0:.1f} Q{x - w * 1.3 + lean * .3:.1f} {(y0 + y1) / 2:.1f} {x + lean:.1f} {y1:.1f} '
                f'Q{x + w * 1.3 + lean * .6:.1f} {(y0 + y1) / 2:.1f} {x + w:.1f} {y0:.1f}Z" fill="{fill}"/>')
    slit = lens(w * .3, y + length * .22, y + length * .68, FUR[1]) if split else ""
    return lens(w, y, y + length, INK) + slit


def bars(rows):
    """Short horizontal stripes for legs: (x, y, width); a negative width points left."""
    return "".join(f'<path d="M{x} {y} q{w * .5} {-5} {w} 5 q{-w * .4} 0 {-w} 3Z" fill="{INK}"/>' for x, y, w in rows)


hairs = "".join(f'<path d="M{x:.0f} {y:.0f} l{rnd.uniform(-9, -5):.1f} {rnd.uniform(1, 4):.1f}" stroke="{c}"/>'
                for x, y, c in ((rnd.uniform(90, 350), rnd.uniform(96, 270), rnd.choice(["#ffc77c", "#ffc77c", "#a9500f"])) for _ in range(620)))
fur = f'<g stroke-width="1.300" stroke-linecap="round" stroke-opacity=".6">{hairs}</g>'
back = "".join(stripe(x, y, h, -9, split=h > 48) for x, y, h in [
    (112, 104, 40), (130, 98, 50), (150, 98, 66), (171, 101, 52), (190, 103, 70), (211, 103, 54), (232, 101, 72), (253, 96, 52), (273, 92, 66),
    (314, 86, 34), (334, 88, 40)])
belly = "".join(stripe(x, 210, -h, 8, 4, split=False) for x, h in [(168, 40), (184, 34), (202, 48), (222, 38), (242, 50), (262, 36), (278, 44)])
belly_fur = "M168 197 " + " ".join(f"l4 {9 + i % 3 * 2} l5 {-9 - i % 3 * 2}" for i in range(13)) + " V188 H168Z"


def grass(n, y0, y1, h0, h1, fill):
    return f'<g fill="{fill}">' + "".join(
        f'<path d="M{x:.0f} {y:.0f} q{b:.1f} {-h * .6:.0f} {b * 1.8:.1f} {-h:.0f} q{-b * .3:.1f} {h * .6:.0f} 5 {h:.0f}Z"/>' for x, y, h, b in
        ((rnd.uniform(-5, 448), rnd.uniform(y0, y1), rnd.uniform(h0, h1), rnd.uniform(-10, 10)) for _ in range(n))) + "</g>"


TAIL = "M102 134 C66 140 58 176 52 208 C48 234 34 246 20 232"
claws = "".join(f'<path d="M{x} 295 q1 -9 6 -9 q5 0 6 9Z" fill="{FUR[0]}" stroke="#8f4812" stroke-width="1.500"/><path d="M{x + 4} 295 l2 -4 l2 4Z" fill="#fff6e4"/>'
                for x in (117, 129, 141, 299, 311, 323))

ART = f"""
{grass(46, 298, 306, 70, 150, "#e9cfc4")}
<path d="M0 290 C120 282 320 286 448 288 V333 H0Z" fill="#c9b77c"/><ellipse cx="238" cy="298" rx="160" ry="9" fill="#96853f"/>
{grass(34, 294, 300, 24, 60, "#b9b069")}
<path d="{TAIL}" fill="none" stroke="{FUR[2]}" stroke-width="17" stroke-linecap="round"/><path d="{TAIL}" fill="none" stroke="{FUR[1]}" stroke-width="12" stroke-linecap="round" transform="translate(-1 -2)"/>
<path d="{TAIL}" fill="none" stroke="{INK}" stroke-width="17" stroke-dasharray="7 11" stroke-dashoffset="-14"/><circle cx="21" cy="233" r="9" fill="{INK}"/>
{shaded("hf", HIND_FAR, *FAR, bars([(192, 196, -30), (192, 210, -30), (188, 224, -26), (184, 238, -22), (188, 252, -20)]))}
{shaded("ff", FORE_FAR, *FAR, bars([(360, 198, -30), (362, 212, -28), (368, 228, -26), (374, 244, -24), (380, 258, -20)]))}
<path d="M178 294 v-7 M190 294 v-7 M366 294 v-7 M379 294 v-7" stroke="#5f2f0b" stroke-width="2" stroke-linecap="round"/>
<path d="{belly_fur}" fill="#fbeedd"/>
{shaded("torso", TORSO, *FUR, f'''
  <path d="M150 208 C186 180 250 182 296 186 C320 184 336 170 350 150 V216 H150Z" fill="#fdf1e2"/><path d="M150 210 C190 194 250 196 310 200 V216 H150Z" fill="#e6cdb0"/>
  {fur}{back}{belly}''')}
{shaded("hind", HIND, *FUR, f'''<path d="M150 200 C136 214 128 236 134 262 L150 262 L170 190Z" fill="#fdf1e2"/>{fur}
  {bars([(90, 150, 42), (90, 164, 46), (94, 178, 42), (98, 192, 38), (104, 206, 32), (106, 220, 26), (102, 234, 22), (102, 248, 20), (106, 262, 16)])}
  <path d="M160 156 C166 178 154 198 140 214" fill="none" stroke="#a9500f" stroke-width="2.500" stroke-linecap="round"/>''')}
{shaded("fore", FORE, *FUR, f'''<path d="M288 214 C296 236 296 256 298 276 L286 276 V214Z" fill="#fdf1e2"/>{fur}
  {bars([(340, 146, -36), (340, 160, -40), (338, 175, -38), (336, 190, -34), (330, 205, -30), (326, 220, -26), (325, 235, -24), (325, 250, -22), (325, 264, -18)])}
  <path d="M280 144 C276 162 282 184 292 202" fill="none" stroke="#a9500f" stroke-width="2.500" stroke-linecap="round"/>''')}
{claws}
<path d="M366 80 C364 62 374 54 384 60 C390 66 390 76 386 86Z" fill="{INK}"/><path d="M371 80 C370 69 376 63 382 67 C385 71 385 78 383 84Z" fill="#e9b9a6"/>
{shaded("head", HEAD, *FUR, f'''
  <path d="M382 118 C394 106 420 104 432 116 V142 L372 170 L340 170 L326 150 C350 156 372 142 382 118Z" fill="#fdf1e2"/>
  <path d="M404 141 C396 150 384 158 372 158 L364 168 L356 158 L344 166 L340 154 C364 156 386 148 398 132 L420 134Z" fill="#e6cdb0"/>
  <path d="M376 86 C386 78 398 84 402 94 C392 97 382 95 376 86Z" fill="#fdf1e2"/>{fur}
  <g fill="{INK}"><path d="M360 68 q8 11 5 24 q-10 -10 -11 -22Z M373 68 q6 8 5 17 q-9 -6 -11 -16Z M384 72 q5 6 5 12 q-7 -3 -9 -10Z M346 72 q8 13 5 26 q-11 -10 -12 -23Z"/>
  <path d="M352 98 q9 6 10 16 q-9 -5 -14 -13Z M340 104 q14 6 16 20 q-14 -5 -20 -16Z M330 116 q16 6 22 20 q-18 -4 -26 -14Z M326 134 q18 0 30 10 q-18 2 -32 -4Z M340 150 q16 -6 32 -2 q-14 8 -30 8Z M374 134 q-2 10 -12 16 q0 -10 6 -18Z"/></g>
  <path d="M400 96 C408 100 414 102 420 104" fill="none" stroke="#a9500f" stroke-width="2" stroke-linecap="round"/>''')}
<path d="M326 98 C316 76 326 56 344 58 C358 60 366 72 362 88 C352 82 336 86 326 98Z" fill="{INK}"/><path d="M334 90 C328 76 334 65 345 67 C353 69 358 76 356 83 C348 80 340 83 334 90Z" fill="#fdf1e2"/>
<path d="M336 88 l5 -14 l1 12 l6 -13 l-1 11 l6 -8" fill="none" stroke="#d8b48e" stroke-width="1.800" stroke-linejoin="round"/>
<path d="M379 101 C385 91 396 92 401 102 C394 107 385 107 379 101Z" fill="#f7c832"/><circle cx="391" cy="100.500" r="3.700" fill="#140c08"/><circle cx="392.300" cy="99" r="1.200" fill="#fff"/>
<path d="M376 104 C383 90 396 90 403 103" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M379 102 C386 108 394 108 401 103" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>
<path d="M416 101 C425 100 432 107 430 114 C423 117 416 112 413 105Z" fill="#d9687a"/><path d="M424 112 q3 1 4 -1" stroke="#7c2c3a" stroke-width="2.200" stroke-linecap="round" fill="none"/>
<path d="M426 116 C424 126 411 131 398 127" fill="none" stroke="{INK}" stroke-width="2.600" stroke-linecap="round"/>
<g fill="{INK}"><circle cx="402" cy="113" r="1.500"/><circle cx="409" cy="116" r="1.500"/><circle cx="400" cy="119" r="1.500"/><circle cx="408" cy="122" r="1.500"/></g>
<path d="M405 114 Q388 112 370 120 M406 118 Q390 122 374 134 M407 121 Q396 130 384 146" fill="none" stroke="#fff" stroke-width="1.400" stroke-linecap="round"/>
{grass(40, 312, 330, 16, 40, "#8c9a45")}{grass(24, 322, 336, 14, 34, "#6f8038")}
"""
save(__file__, ART)
