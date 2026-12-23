"""Bearded iris: three upright standards, three drooping falls with veins and a yellow beard, sword leaves."""
from _card import save

FALL = "M0 0 C26 -14 62 -8 76 24 C86 50 78 84 58 98 C44 92 38 96 28 86 C12 70 -2 34 0 0Z"
veins = "".join(f'<path d="M6 6 Q{40 - i * 4} {14 + i * 7} {70 - i * 9} {48 + i * 11}"/>' for i in range(5))
beard = "".join(f'<circle cx="{4 + i * 5}" cy="{6 + i * 4.4 + (i % 2) * 3}" r="{4.6 - i * .25:.1f}"/>' for i in range(9))
side_fall = f"""<path d="{FALL}" fill="#5a3fc4"/><path d="M58 98 C44 92 38 96 28 86 C12 70 -2 34 0 0 C10 44 30 74 58 98Z" fill="#472fa6"/>
<g fill="none" stroke="#a893f0" stroke-width="1.800" stroke-linecap="round">{veins}</g><g fill="#f6c02e">{beard}</g>"""

ART = f"""
<path d="M172 340 C160 260 128 200 92 150 C96 220 120 290 150 340Z" fill="#3c8542"/><path d="M160 340 C146 270 122 210 96 160" fill="none" stroke="#6db36b" stroke-width="2.500"/>
<path d="M276 340 C290 270 326 224 368 188 C358 246 332 300 304 340Z" fill="#3c8542"/><path d="M290 340 C306 280 332 236 362 198" fill="none" stroke="#6db36b" stroke-width="2.500"/>
<path d="M196 340 C186 290 168 250 144 216 C148 264 160 306 176 340Z" fill="#54a055"/>
<path d="M252 340 C262 298 284 262 312 238 C304 280 290 312 274 340Z" fill="#54a055"/>
<path d="M224 200 C226 250 224 300 222 340" stroke="#4c9150" stroke-width="11" fill="none"/>
<path d="M212 206 C206 180 214 164 224 158 C236 164 242 180 236 206 C230 216 218 216 212 206Z" fill="#7fb56a"/>
<path d="M224 156 C190 136 176 92 194 52 C202 44 208 48 214 40 C222 34 230 34 236 40 C242 48 250 44 256 54 C272 94 258 136 224 156Z" fill="#7d66e0"/>
<path d="M222 150 C216 110 216 74 222 44 M212 142 C200 112 198 82 206 56 M234 142 C248 112 250 82 243 56" fill="none" stroke="#b3a3f5" stroke-width="2" stroke-linecap="round"/>
<path d="M220 158 C182 156 152 124 156 82 C158 70 168 72 174 64 C184 58 194 64 198 74 C214 100 224 128 220 158Z" fill="#9a86ef"/>
<path d="M228 158 C266 156 296 124 292 82 C290 70 280 72 274 64 C264 58 254 64 250 74 C234 100 224 128 228 158Z" fill="#9a86ef"/>
<path d="M216 148 C196 128 180 104 174 78 M214 138 C204 116 196 98 190 78" fill="none" stroke="#c9bdfb" stroke-width="2" stroke-linecap="round"/>
<path d="M232 148 C252 128 268 104 274 78 M234 138 C244 116 252 98 258 78" fill="none" stroke="#c9bdfb" stroke-width="2" stroke-linecap="round"/>
<g id="fall" transform="translate(230 154) rotate(-6) scale(1.150 1)">{side_fall}</g>
<g transform="translate(218 154) scale(-1 1) rotate(-6) scale(1.150 1)">{side_fall}</g>
<path d="M224 152 C246 160 262 190 258 222 C254 246 238 252 232 262 C226 268 220 266 216 260 C208 250 194 244 190 222 C186 190 202 160 224 152Z" fill="#6a4fd6"/>
<g fill="none" stroke="#a893f0" stroke-width="1.800" stroke-linecap="round"><path d="M224 170 V252 M218 172 C210 196 208 220 212 244 M230 172 C238 196 240 220 236 244 M212 174 C200 192 196 208 199 226 M236 174 C248 192 252 208 249 226"/></g>
<g fill="#f6c02e">{"".join(f'<circle cx="{224 + (-3 if i % 2 else 3)}" cy="{160 + i * 5}" r="{4.8 - i * .25:.1f}"/>' for i in range(10))}</g>
"""
save(__file__, ART)
