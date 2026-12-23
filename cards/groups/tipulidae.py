"""Crane fly on the window at night: all leg, no bite."""
from _bug import *

BR = fur("#a8845c")
P = [(0, -10, 10), (0, 30, 8), (0, 90, 9), (0, 122, 5)]
half = legs([[(8, -40), (70, -96), (92, -150), (124, -168)], [(10, -30), (112, -50), (176, -10), (196, 22)], [(8, -18), (70, 50), (92, 118), (128, 146)]], 5, BR) + line("M4 -66 C12 -80 22 -84 30 -96", 2.6, "#6b4c2c") + glass("M8 -36 C46 -44 110 -22 144 10 C152 24 138 32 120 28 C76 22 30 0 8 -22Z", "M12 -32 C60 -30 110 -6 142 18 M12 -26 C50 -14 94 10 126 24 M70 -26 L60 4 M104 -10 L94 18", "#f7efdc", "#8a6c48", .8) + line("M10 -14 L28 -2", 3, "#6b4c2c") + '<circle cx="29" cy="-1" r="4" fill="#6b4c2c"/>'
ART = f"""<rect width="448" height="333" fill="#2c3f66"/><circle cx="372" cy="70" r="34" fill="#f7edc4"/><g fill="#d9e0f0"><circle cx="40" cy="60" r="2"/><circle cx="120" cy="30" r="2"/><circle cx="270" cy="30" r="2"/><circle cx="60" cy="230" r="2"/><circle cx="410" cy="190" r="2"/><circle cx="170" cy="100" r="1.600"/></g><path d="M0 0 H448 V333 H0Z M16 16 V317 H432 V16Z" fill="#e6dccb" fill-rule="evenodd"/><path d="M212 16 h20 V317 h-20Z" fill="#e6dccb"/><path d="M230 16 h4 V317 h-4Z M16 313 h416 v5 H16Z" fill="#b8a88c"/>
{at(200, 178, -22, f'''{flip(half)}{shaded("body", tube(*P), *BR, line(" ".join(f"M-14 {y} q14 6 28 0" for y in range(10, 120, 14)), 3, "#6b4c2c"))}{oval("chest", 0, -34, 14, 22, BR, line("M0 -20 V20", 4, "#6b4c2c"))}{oval("head", 0, -62, 9, 9, BR)}{facet(-7, -64, 5, 5, "#17110d")}{facet(7, -64, 5, 5, "#17110d")}''', .84)}"""
save(__file__, ART)
