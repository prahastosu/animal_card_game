"""Hornwort: a ruffled green rosette sprouting horns that split from the tip to shed golden spores."""
from _plant import *

horn_ = lambda x, h, b, split=False: (line(f"M{x} 262 C{x} {262 - h * .5:.0f} {x + b * .6:.0f} {262 - h * .8:.0f} {x + b} {262 - h}", 12, "#6fae45") + line(f"M{x - 2} 256 C{x - 2} {262 - h * .5:.0f} {x + b * .6 - 2:.0f} {262 - h * .8:.0f} {x + b - 2} {264 - h}", 3, "#b8e08c") if not split else
    line(f"M{x} 262 C{x} {262 - h * .4:.0f} {x} {262 - h * .6:.0f} {x} {262 - h * .62:.0f}", 13, "#6fae45") + line(f"M{x - 2} {262 - h * .6:.0f} C{x - 4} {262 - h * .8:.0f} {x - 26} {262 - h * .8:.0f} {x - 24} {262 - h} M{x + 2} {262 - h * .6:.0f} C{x + 4} {262 - h * .8:.0f} {x + 26} {262 - h * .84:.0f} {x + 30} {266 - h}", 8, "#8a6a2c") + line(f"M{x} {262 - h * .6:.0f} V{250 - h}", 4, "#e8b83c"))
ruffle = lambda cx, cy, rx, ry, c, n: '<path d="M' + " ".join(f"{'' if i == 0 else 'Q' + f'{cx + rx * 1.22 * cos(radians((i - .5) * 360 / n)):.0f} {cy + ry * 1.22 * sin(radians((i - .5) * 360 / n)):.0f} '}{cx + rx * cos(radians(i * 360 / n)):.0f} {cy + ry * sin(radians(i * 360 / n)):.0f}" for i in range(n + 1)) + f'Z" fill="{c}"/>'
ART = f"""{close("#d9d6c4", "#eeebdd")}{shaded("soil", "M-10 343 V268 C100 246 330 250 458 272 V343Z", *fur("#7a5a40"))}{ruffle(224, 282, 152, 36, "#3f7a34", 17)}{horn_(130, 130, -22)}{horn_(318, 124, 26)}{horn_(176, 176, -10)}{horn_(276, 162, 14)}{horn_(226, 206, 0, True)}{ruffle(224, 288, 126, 28, "#5f9c45", 14)}{ruffle(214, 292, 84, 18, "#7fbf54", 11)}
<g fill="#e8b83c">{"".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x, y in ((206, 40), (222, 26), (244, 36), (262, 52), (190, 60), (276, 34), (254, 20)))}</g>"""
save(__file__, ART)
