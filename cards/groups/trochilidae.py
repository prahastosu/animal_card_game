"""Bee hummingbird hovering at a trumpet flower: the smallest bird, throat like a live coal."""
from _feather import *

TEAL = fur("#2f9f96")
RUBY = "#e0305a"
blur = lambda n, d, o: f'<path d="{d}" fill="#bcd6e6" fill-opacity="{o}"/>'
flower = lambda n, x, y, r, s: at(x, y, r, shaded(n, "M0 -7 C24 -8 46 -14 66 -30 C74 -16 74 16 66 30 C46 14 24 8 0 7Z", *fur("#f07a3c")) + '<ellipse cx="67" rx="9" ry="29" fill="#c9502a"/><path d="M60 0 H84 M60 -4 L82 -10 M60 4 L82 10" stroke="#f7d56a" stroke-width="3" stroke-linecap="round"/>', s)
ART = f"""{line("M448 40 C420 60 412 110 420 170 C424 230 416 290 430 340", 6, "#5a8a38")}{leaf(418, 206, 200, 1.4)}{leaf(422, 250, 160, 1.2)}{leaf(414, 100, 220, 1.1)}{flower("f1", 416, 138, 186, 1.1)}{flower("f2", 420, 284, 166, .85)}{flower("f3", 416, 60, 214, .7)}
{blur("a", "M196 148 C200 90 236 34 286 14 C300 40 280 110 234 158Z", .75)}{blur("b", "M196 148 C182 96 196 40 232 10 C256 36 256 104 232 158Z", .55)}
{feathers(126, 250, 112, 154, 6, 58, 16, ("#1f6f78", "#2b8a8c"))}
{shaded("body", tube((120, 254, 9), (146, 226, 24), (178, 188, 34), (208, 154, 29), (222, 126, 22)), *TEAL, '<path d="M250 140 C240 190 200 230 150 262 L190 280 L280 200 V130Z" fill="#eef0ea"/>')}
{line("M176 226 l10 14 M186 220 l12 12", 4, "#4a4448")}
{blur("c", "M196 164 C140 136 60 128 16 150 C20 184 110 204 192 188Z", .8)}{blur("d", "M196 164 C146 120 76 86 28 92 C24 124 100 170 188 186Z", .55)}{shaded("w", "M214 156 C196 146 176 152 172 166 C180 182 204 186 216 176Z", *TEAL)}
{at(232, 108, 8, '<path d="M24 0 L108 5 L24 9Z" fill="#2b262b"/>' + shaded("head", "M-32 4 C-34 -26 -8 -36 12 -28 C30 -20 34 0 24 14 C10 34 -28 32 -32 4Z", *TEAL, f'<path d="M28 0 C16 -2 4 4 -8 0 C-20 8 -20 26 -6 44 H40 V0Z" fill="{RUBY}"/>' + line("M-2 10 q6 5 12 0 M12 12 q5 4 10 0 M-6 20 q6 5 12 0 M8 22 q5 4 10 0", 2.200, "#ff7a94")) + look(8, -9, 6, "#1c1412", "#1b4f4c"))}"""
save(__file__, ART)
