"""Sago palm, not a palm but a cycad, wearing its great golden cone in a crown of stiff fronds."""
from _plant import *

fr = "".join(feather_leaf([(224, 206), (224 + dx * .55, 206 + dy * .6 - 24), (224 + dx, 206 + dy)], 36, 8, c, 1, 56, 6, kind="lance") for dx, dy, c in ((-186, 34, "#2f6a3c"), (186, 34, "#2f6a3c"), (-190, -44, "#3f7a3c"), (190, -44, "#3f7a3c"), (-150, -112, "#4f8f42"), (150, -112, "#4f8f42"), (-84, -156, "#5f9c45"), (84, -156, "#5f9c45")))
C = [(224, 214, 26), (224, 160, 36), (224, 104, 28), (224, 66, 10)]
scales = "".join(f'<path d="M{x - 11} {y} L{x} {y - 9} L{x + 11} {y} L{x} {y + 9}Z" fill="#f7d98c" stroke="#b8862c" stroke-width="2.500"/>' for j, y in enumerate(range(66, 226, 10)) for x in range(180 + j % 2 * 12, 272, 24))
T = [(224, 306, 40), (224, 262, 42), (224, 214, 32)]
ART = f"""{outdoors("#f3ead3", "#dcd3a0", "#c9b06c", "#a88a4c")}{shaded("trunk", tube(*T), *fur("#7a5a3c"), "".join(f'<path d="M{x - 10} {y} L{x} {y - 8} L{x + 10} {y} L{x} {y + 9}Z" fill="#96714c"/>' for j, y in enumerate(range(206, 330, 13)) for x in range(176 + j % 2 * 12, 280, 24)))}{fr}{shaded("cone", tube(*C), *fur("#e8b83c"), scales)}"""
save(__file__, ART)
