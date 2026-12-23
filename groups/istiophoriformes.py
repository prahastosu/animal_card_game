"""Sailfish: sail taller than the body, long bill, vertical bars of pale spots, crescent tail."""
from _fish import *
from _reptile import fish

BODY = """M70 190 C120 172 190 150 262 152 C306 153 334 164 352 174 L438 182 C440 184 440 186 437 187 L356 194
C338 208 304 218 262 220 C190 222 120 206 70 198Z"""
SAIL = "M296 156 C292 112 268 58 226 38 C214 48 206 44 196 50 C186 60 176 58 166 72 C156 86 146 88 138 104 C130 120 122 136 118 176 L200 160Z"
rays = "".join(f'<path d="M{286 - i * 15} 160 Q{280 - i * 15.5} 100 {262 - i * 15} {50 + (i - 2) ** 2 * 1.2:.0f}"/>' for i in range(11))
spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [
    (246, 66, 4), (228, 60, 4), (240, 86, 4), (218, 80, 5), (256, 100, 4), (232, 108, 4), (206, 104, 5), (192, 78, 4), (184, 100, 4), (170, 92, 4),
    (164, 116, 4), (212, 130, 4), (188, 126, 4), (264, 126, 4), (240, 134, 3), (148, 132, 3), (170, 142, 3)])
bars = "".join(f'<circle cx="{x}" cy="{y}" r="2.300"/>' for x in range(112, 310, 20) for y in range(158, 182, 8))

NAVY, FIN = fur("#22438c"), fur("#1b3f8f")
PREY = ("#eef4f7", "#b9cdd9", "#7f9fb4")
ART = f"""<rect width="448" height="333" fill="#8fcbdc"/><path d="M0 0 H448 V40 C340 58 230 30 130 48 C80 56 40 52 0 44Z" fill="#b5dfe9"/><path d="M0 262 C120 244 300 282 448 254 V333 H0Z" fill="#76b8cc"/>
{fish("f1", 396, 92, 8, .8, PREY)}{fish("f2", 350, 66, -4, .7, PREY)}{fish("f3", 412, 128, 14, .7, PREY)}{fish("f4", 392, 262, -10, .8, PREY)}{fish("f5", 340, 288, -4, .7, PREY)}
{line("M16 92 H70 M8 292 H96 M150 306 H230", 5, "#c3e6ef")}
{shaded("sail", SAIL, *fur("#2d5fc4"), f'<g fill="none" stroke="#1b3f8f" stroke-width="2.500">{rays}</g><g fill="#142a63">{spots}</g>')}
{shaded("tail", "M76 194 C58 170 44 136 20 118 C28 150 38 176 52 194 C38 214 28 240 22 272 C46 252 60 220 76 196Z", *FIN)}
<path d="M108 180 C104 170 100 164 92 160 C96 170 94 178 96 184Z M112 206 C106 214 100 218 92 220 C96 212 96 206 98 202Z" fill="#1b3f8f"/>
{shaded("anal", "M160 206 C158 226 148 236 134 242 C140 228 138 218 136 204Z", *FIN)}
{shaded("body", BODY, *NAVY, f'''<path d="M60 197 C150 186 240 192 356 187 L450 185 V240 H60Z" fill="#dfe7ee"/><path d="M60 206 C140 212 220 222 356 202 V240 H60Z" fill="#b3c3d3" transform="translate(0 8)"/>
  <path d="M60 193 C150 182 230 187 304 185" fill="none" stroke="#c08a3e" stroke-width="5"/><g fill="#8fb7ec">{bars}</g>''')}
{shaded("pec", "M300 200 C286 206 262 220 232 224 C252 210 270 198 292 192Z", *FIN)}
{line("M298 212 C286 236 266 262 240 276 M304 212 C294 240 278 266 254 284", 3, "#1b3f8f")}{line("M310 160 C302 176 304 198 314 210", 3, "#142a63")}{line("M382 190 C366 192 350 193 338 191", 2.5, "#142a63")}
<circle cx="334" cy="177" r="7.500" fill="#f4f0dc"/><circle cx="335" cy="177" r="4.800" fill="#10131f"/><circle cx="337" cy="175" r="1.500" fill="#fff"/>
"""
save(__file__, ART)
