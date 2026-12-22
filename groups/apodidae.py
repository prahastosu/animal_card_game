"""Common swift scything through the sky: it eats, drinks and even sleeps on the wing."""
from _feather import *

SOOT = fur("#5a4c46")
cloud = lambda x, y, s: at(x, y, 0, '<path d="M-60 14 C-66 -2 -48 -12 -34 -8 C-28 -28 4 -30 12 -14 C28 -24 52 -12 46 2 C60 4 60 16 50 16 H-52Z" fill="#ffffff" fill-opacity=".85"/>', s)
blade = lambda n, d, t: shaded(n, d, *t)
bug = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="4" ry="2.800" fill="#3a3330"/><path d="M{x - 1} {y - 2} q-6 -8 -9 -3 q2 4 9 3Z M{x + 1} {y - 2} q5 -9 9 -4 q-2 5 -9 4Z" fill="#c9c4c0"/>'
ART = f"""{cloud(84, 66, .9)}{cloud(360, 262, 1.1)}{cloud(120, 290, .7)}
<g transform="translate(28 18) scale(.92) rotate(-8 224 166)">{blade("wf", "M232 146 C250 96 292 54 372 26 C388 22 390 30 380 38 C330 74 294 112 276 166Z", far(SOOT))}{line("M262 140 C280 104 312 72 352 46 M270 152 C284 122 308 94 336 70", 2.400, "#2c2320")}
<path d="M112 186 L46 168 L90 192 L50 216 L118 204Z" fill="#4a3d38"/>
{shaded("body", tube((104, 194, 8), (150, 188, 20), (206, 178, 29), (260, 166, 27), (296, 156, 20)), *SOOT)}
{shaded("w", "M264 170 C236 132 170 92 84 86 C44 84 16 96 4 112 C2 120 8 124 18 120 C70 108 122 128 156 162 C176 182 200 200 224 200 C246 198 262 186 264 170Z", *fur("#6b5b54"), line("M30 108 C90 96 150 124 190 172 M60 100 C120 100 170 130 206 176 M100 98 C150 108 190 138 224 180", 2.400, "#453833"))}
{at(300, 150, 0, '<path d="M20 2 L34 7 L18 12Z" fill="#241c1a"/>' + shaded("head", "M-24 2 C-22 -18 4 -22 18 -8 C26 0 24 12 12 16 C-6 20 -24 18 -24 2Z", *SOOT, '<path d="M4 8 C14 4 24 6 30 12 V26 H-4Z" fill="#d9cfc4"/>') + look(6, -3, 5, "#1c1412", "#3a2f2b"))}</g>
{bug(398, 116)}{bug(416, 150)}{bug(384, 176)}"""
save(__file__, ART)
