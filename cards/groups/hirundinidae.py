"""Barn swallow feeding its brood on the wing: deep forked tail, red throat, mud nest."""
from _feather import *

NAVY = fur("#2f4f94")
RUST = "#b8482c"


def chick(x, y, r):
    return at(x, y, r, '<path d="M-15 24 C-17 4 -12 -6 0 -6 C12 -6 17 4 15 24Z" fill="#4a5a80"/><path d="M-16 -2 L0 6 L16 -2 L9 -26 L0 -20 L-9 -26Z" fill="#f7c93c"/><path d="M-11 -3 L0 3 L11 -3 L6 -19 L0 -15 L-6 -19Z" fill="#e0503c"/><circle cx="-10" cy="6" r="2.2" fill="#14120f"/><circle cx="10" cy="6" r="2.2" fill="#14120f"/>')


ART = f"""<path d="M330 0 H448 V333 H400 V60 H330Z" fill="#a8825c"/><path d="M330 46 H400 V60 H330Z M400 60 h10 V333 H400Z" fill="#7a5a3c"/>{chick(326, 184, -24)}{chick(354, 176, -12)}{chick(382, 182, -4)}
{shaded("nest", "M302 198 C320 192 370 190 402 196 V270 C360 268 312 240 302 198Z", "#b09678", "#8f765a", "#65523c", line("M318 212 q8 6 16 0 M344 214 q8 6 16 0 M372 212 q8 6 16 0 M332 230 q8 6 16 0 M360 234 q8 6 16 0 M376 252 q8 6 14 0", 3, "#6b563e"))}
<g transform="translate(-6 4)">{shaded("wf", "M196 158 C186 110 200 60 250 14 C262 6 268 12 262 24 C250 70 246 120 234 164Z", *far(NAVY))}
<path d="M106 192 L12 176 C40 186 70 194 92 204 L22 250 C60 238 96 220 122 208Z" fill="#22386c"/>{shaded("body", tube((104, 198, 9), (142, 190, 24), (190, 178, 33), (226, 164, 26)), *NAVY, '<path d="M90 208 C140 204 200 194 260 168 V240 H90Z" fill="#f5e6d0"/>')}
{shaded("w", "M216 164 C196 124 140 84 60 66 C40 62 34 68 46 78 C84 106 110 140 142 170 C166 190 206 188 216 164Z", *NAVY, line("M70 76 C116 98 150 130 170 166 M60 72 C120 90 166 122 192 162", 2.6, "#1b2f5c"))}
{at(246, 150, -6, bill("b", 24, 3, 2, 18, 11, INKS, gape=8) + '<ellipse cx="46" cy="6" rx="6" ry="4" fill="#3a3330"/><path d="M44 2 q-4 -10 -9 -6 q2 6 9 6Z M48 2 q6 -10 10 -5 q-3 6 -10 5Z" fill="#c9c4c0"/>' + shaded("head", "M-28 6 C-30 -18 -8 -28 12 -22 C28 -16 32 0 22 14 C8 24 -24 24 -28 6Z", *NAVY, f'<path d="M36 -16 C24 -16 18 -12 18 -6 C18 2 6 6 0 14 L4 34 H36Z" fill="{RUST}"/>') + look(8, -5, 5, "#1c1410", "#1b2f5c"))}</g>"""
save(__file__, ART)
