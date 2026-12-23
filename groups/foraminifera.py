"""Forams: a bubbly Globigerina trailing spines, and coin-like Nummulites, the stuff of the pyramids."""
from _germ import *

spine_ = "".join(line(f"M{160 + 40 * cos(radians(a)):.0f} {130 + 40 * sin(radians(a)):.0f} L{160 + (128 + a % 3 * 9) * cos(radians(a)):.0f} {130 + (118 + a % 4 * 6) * sin(radians(a)):.0f}", 2.6, "#fbeedb") for a in range(0, 360, 10))
pores = lambda r: grains(0, 0, r * .74, r * .74, int(r * .7), 2.6, "#c98a5c")
glob = "".join(ball(n, x, y, r, fur("#f3c9a0"), r, 0, pores(r)) for n, x, y, r in (("g0", 116, 108, 32), ("g1", 142, 78, 38), ("g2", 200, 100, 48), ("g3", 176, 166, 58)))
num = lambda x, y, s: at(x, y, 0, '<circle r="62" fill="#a8845c"/><circle r="57" fill="#ead3a8"/>' + line("M" + " L".join(f"{(4 + i * .86) * cos(i * .33):.1f} {(4 + i * .86) * sin(i * .33):.1f}" for i in range(60)), 4, "#a8845c") + line(" ".join(f"M{(4 + i * .86) * cos(i * .33):.1f} {(4 + i * .86) * sin(i * .33):.1f} L{(4 + (i - 19) * .86) * cos(i * .33):.1f} {(4 + (i - 19) * .86) * sin(i * .33):.1f}" for i in range(20, 60)), 2.4, "#a8845c"), s)
pyr = '<path d="M250 250 L322 172 L396 250Z" fill="#e0b870"/><path d="M322 172 L396 250 H340Z" fill="#b88f4c"/><path d="M354 250 L402 200 L450 250Z" fill="#e0b870"/><path d="M402 200 L450 250 H414Z" fill="#b88f4c"/>'
ART = f"""<rect width="448" height="333" fill="#3f9cb4"/><path d="M230 343 C236 260 210 200 300 130 C350 96 410 96 458 90 V343Z" fill="#f7e6c0"/>{pyr}<path d="M232 343 C234 300 236 270 240 250 H458 V343Z" fill="#d9b478"/>{spine_}{glob}{num(330, 284, .66)}{num(410, 294, .5)}{num(266, 302, .42)}"""
save(__file__, ART)
