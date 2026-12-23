"""Bacillota: yogurt-making Lactobacillus rods beside a golden bunch of Staphylococcus."""
from _germ import *

pot = shaded("jar", "M34 150 H176 L164 296 Q162 306 150 306 H60 Q48 306 46 296Z", "#ffffff", "#e6eff5", "#b9cbd9", '<path d="M30 178 C60 168 90 188 120 176 C146 168 164 180 184 174 V320 H30Z" fill="#fffaf0"/><rect x="30" y="218" width="160" height="48" fill="#8fb4e0"/>' + '<circle cx="105" cy="242" r="15" fill="#e0506a"/>') + '<rect x="26" y="138" width="158" height="17" rx="8" fill="#5f86c0"/>' + line("M140 138 L176 66", 11, "#b8c4cf") + '<ellipse cx="180" cy="56" rx="15" ry="22" fill="#cfd9e2" transform="rotate(26 180 56)"/>'
st = [(300 + a, 232 + b) for a, b in ((-46, -8), (-16, -26), (18, -24), (50, -6), (-32, 22), (0, 6), (34, 24), (-10, 38), (16, 46), (66, 26))]
ART = f"""{close("#f7ecd9", "#fdf7ec")}{pot}{rod([(226, 70, 21), (296, 58, 21)], "#6f8fe0", .8, 1)}{rod([(338, 60, 21), (404, 82, 21)], "#6f8fe0", .8, 1)}{rod([(240, 134, 20), (316, 128, 20)], "#6f8fe0", .8, 1)}{rod([(358, 138, 20), (416, 168, 20)], "#6f8fe0", .7, 1)}{"".join(ball_germ(x, y, 22, "#f0a82c", 0, 6) for x, y in st)}"""
save(__file__, ART)
