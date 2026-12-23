"""Amoeba proteus flowing around its lunch, with a yellow slime mould fanning over a log below."""
from _germ import *

am = "M120 116 C86 104 34 112 32 84 C32 58 88 76 118 70 C124 44 116 16 142 16 C166 18 154 50 170 58 C204 46 232 20 252 34 C270 50 226 66 232 82 C262 92 306 60 330 74 C344 84 338 96 326 100 C340 112 336 128 318 128 C290 126 268 122 250 134 C250 152 282 164 268 182 C248 194 230 160 206 156 C190 168 186 200 166 198 C148 192 160 162 152 148 C130 146 104 172 88 158 C78 142 108 130 120 116Z"
veins = "".join(line(f"M190 316 C{230 + i * 4} {306 - i * 7} {270 + i * 6} {300 - i * 12} {410 - i * 21} {300 - i * 12 - (i * (6 - i)) * 2}", 6, "#c98a10") for i in range(7))
edge = "".join(f'<circle cx="{410 - i * 11.500:.0f}" cy="{302 - i * 6 - i * (12 - i) * .55:.0f}" r="15" fill="#f7d43c"/>' for i in range(13))
fan_ = edge + '<path d="M186 318 C230 280 250 240 280 226 C340 218 400 260 412 306 C340 322 260 326 186 318Z" fill="#f7d43c"/>' + veins


ART = f"""{close("#e0ecec", "#f0f6f6")}{shaded("log", "M-10 262 C100 244 330 250 458 262 V343 H-10Z", *fur("#8a6448"), line("M20 290 H140 M180 310 H330 M30 322 H120 M360 296 H440", 4, "#6a4a34"))}{fan_}{line("M40 300 C100 316 140 320 200 314 M96 312 C110 324 130 330 150 334", 11, "#f0b81c")}{skin(am, "#8fb8d9", 6, grains(190, 104, 70, 34, 26, 3, "#5f86a8"))}{nucleus(184, 100, 20, "#6f4fa8")}<circle cx="140" cy="122" r="13" fill="#fff" fill-opacity=".7"/><circle cx="232" cy="112" r="16" fill="#fff" fill-opacity=".7"/>{ball_germ(232, 112, 9, "#5fae4c")}{ball_germ(356, 100, 13, "#5fae4c", 0, 4)}{ball_germ(400, 60, 11, "#5fae4c", 0, 4)}"""
save(__file__, ART)
