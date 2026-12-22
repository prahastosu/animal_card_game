"""Sailfish: sail taller than the body, long bill, vertical bars of pale spots, crescent tail."""
from _card import save

BODY = """M70 190 C120 172 190 150 262 152 C306 153 334 164 352 174 L438 182 C440 184 440 186 437 187 L356 194
C338 208 304 218 262 220 C190 222 120 206 70 198Z"""
SAIL = "M296 156 C292 112 268 58 226 38 C214 48 206 44 196 50 C186 60 176 58 166 72 C156 86 146 88 138 104 C130 120 122 136 118 176 L200 160Z"
rays = "".join(f'<path d="M{286 - i * 15} 160 Q{280 - i * 15.5} 100 {262 - i * 15} {50 + (i - 2) ** 2 * 1.2:.0f}"/>' for i in range(11))
spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [
    (246, 66, 4), (228, 60, 4), (240, 86, 4), (218, 80, 5), (256, 100, 4), (232, 108, 4), (206, 104, 5), (192, 78, 4), (184, 100, 4), (170, 92, 4),
    (164, 116, 4), (212, 130, 4), (188, 126, 4), (264, 126, 4), (240, 134, 3), (148, 132, 3), (170, 142, 3)])
bars = "".join(f'<circle cx="{x}" cy="{y}" r="2.300"/>' for x in range(112, 310, 20) for y in range(158, 182, 8))

ART = f"""
<g fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="4" stroke-linecap="round"><path d="M20 60 q16 -12 32 0 t32 0 M330 82 q16 -12 32 0 t32 0 M300 286 q16 -12 32 0 t32 0"/></g>
<clipPath id="s"><path d="{SAIL}"/></clipPath><clipPath id="b"><path d="{BODY}"/></clipPath>
<path d="{SAIL}" fill="#2d5fc4"/>
<g clip-path="url(#s)"><g fill="none" stroke="#1b3f8f" stroke-width="2.500">{rays}</g><g fill="#142a63">{spots}</g></g>
<path d="M76 194 C58 170 44 136 20 118 C28 150 38 176 52 194 C38 214 28 240 22 272 C46 252 60 220 76 196Z" fill="#1b3f8f"/>
<path d="M108 180 C104 170 100 164 92 160 C96 170 94 178 96 184Z M112 206 C106 214 100 218 92 220 C96 212 96 206 98 202Z" fill="#1b3f8f"/>
<path d="M160 212 C158 226 148 236 134 242 C140 228 138 218 140 209Z" fill="#1b3f8f"/>
<path d="{BODY}" fill="#22438c"/>
<g clip-path="url(#b)"><path d="M60 197 C150 186 240 192 356 187 L450 185 V240 H60Z" fill="#dfe7ee"/>
  <path d="M60 193 C150 182 230 187 304 185" fill="none" stroke="#c08a3e" stroke-width="5"/>
  <g fill="#8fb7ec">{bars}</g></g>
<path d="M300 200 C286 206 262 220 232 224 C252 210 270 198 292 192Z" fill="#1b3f8f"/>
<path d="M298 212 C286 236 266 262 240 276 M304 212 C294 240 278 266 254 284" fill="none" stroke="#1b3f8f" stroke-width="3" stroke-linecap="round"/>
<path d="M310 160 C302 176 304 198 314 210" fill="none" stroke="#142a63" stroke-width="3" stroke-linecap="round"/>
<path d="M382 190 C366 192 350 193 338 191" fill="none" stroke="#142a63" stroke-width="2.500" stroke-linecap="round"/>
<circle cx="334" cy="177" r="7.500" fill="#f4f0dc"/><circle cx="335" cy="177" r="4.800" fill="#10131f"/><circle cx="337" cy="175" r="1.500" fill="#fff"/>
"""
save(__file__, ART)
