"""Monarch butterfly: orange cells between black veins, double row of white dots in the margin."""
from _card import save

FORE = "M228 138 C250 92 310 46 382 34 C398 32 404 42 400 56 C392 92 372 118 356 146 C340 170 290 172 232 164Z"
HIND = "M230 160 C276 160 326 168 344 192 C356 214 340 244 318 262 C300 278 276 282 262 268 C246 246 234 204 230 160Z"
# orange cells; the dark wing underneath shows through as the veins
fore_cells = ["M240 138 C258 106 290 80 322 66 C318 92 300 118 268 138Z", "M329 64 L352 54 C350 74 340 90 322 104 C328 90 330 76 329 64Z",
              "M318 112 C334 102 346 90 353 76 L366 82 C360 98 350 112 338 122 L304 128Z", "M276 141 L300 132 L334 127 C330 136 324 143 316 149 L268 152Z",
              "M242 145 L268 143 L258 154 L240 157Z"]
hind_cells = ["M238 168 C254 166 270 170 280 178 C286 190 280 202 268 206 C252 200 242 186 238 168Z", "M284 173 L318 182 C324 188 326 194 325 200 L290 192Z",
              "M291 198 L324 207 C322 216 318 223 312 229 L284 206Z", "M279 209 L307 233 C301 240 295 245 288 248 L272 211Z",
              "M266 212 L282 250 C276 253 271 253 267 251 L254 208Z"]
dots = [(388, 46, 3.6), (374, 46, 3), (391, 60, 3), (378, 62, 3), (386, 74, 3.4), (372, 78, 2.6), (380, 88, 3), (372, 102, 3.2), (360, 108, 2.4),
        (363, 116, 3), (354, 130, 3), (344, 134, 2.4), (346, 143, 2.8), (334, 151, 2.8), (322, 157, 2.4),
        (336, 190, 3), (344, 204, 3), (334, 208, 2.3), (341, 219, 3), (330, 222, 2.3), (334, 234, 3), (321, 236, 2.3), (324, 247, 3), (311, 248, 2.3),
        (311, 259, 3), (298, 257, 2.3), (296, 269, 3), (281, 262, 2.3), (278, 273, 2.6)]

ART = f"""<g transform="translate(0 10)">
<g id="w">
  <path d="{HIND}" fill="#1d1512"/><g fill="#f0952f">{"".join(f'<path d="{d}"/>' for d in hind_cells)}</g>
  <path d="{FORE}" fill="#1d1512"/><g fill="#ec7a1c">{"".join(f'<path d="{d}"/>' for d in fore_cells)}</g>
  <path d="M358 56 l12 -3 l-3 9 l-11 5Z M362 72 l9 -3 l-3 8 l-7 1Z" fill="#f6b663"/>
  <g fill="#fff">{"".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in dots)}</g>
  <path d="M227 108 C232 84 242 66 256 54" fill="none" stroke="#1d1512" stroke-width="3" stroke-linecap="round"/><ellipse cx="258" cy="52" rx="6" ry="4" transform="rotate(-42 258 52)" fill="#1d1512"/>
</g>
<use href="#w" transform="matrix(-1 0 0 1 448 0)"/>
<path d="M224 164 C234 170 235 200 230 232 C228 244 226 250 224 250 C222 250 220 244 218 232 C213 200 214 170 224 164Z" fill="#2b201b"/>
<path d="M216 190 h16 M216 203 h16 M217 216 h14 M219 229 h10" stroke="#5d483c" stroke-width="2.500"/>
<ellipse cx="224" cy="146" rx="12" ry="24" fill="#1d1512"/><circle cx="224" cy="116" r="10" fill="#1d1512"/>
<g fill="#fff"><circle cx="219" cy="112" r="1.800"/><circle cx="229" cy="112" r="1.800"/><circle cx="218" cy="134" r="2"/><circle cx="230" cy="134" r="2"/><circle cx="218" cy="148" r="2"/><circle cx="230" cy="148" r="2"/></g>
</g>"""
save(__file__, ART)
