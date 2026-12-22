"""Sunflower: not one flower but a thousand, packed in spirals, with a dandelion clock blowing past."""
from _plant import *

seeds = "".join(f'<circle cx="{r * cos(i * 2.39996):.1f}" cy="{r * sin(i * 2.39996):.1f}" r="4.600" fill="{"#8a5a2c" if i > 70 else "#b8863c" if i < 26 else "#6f4522"}"/>' for i in range(120) for r in (5.6 * i ** .5,))
sun = petals(0, 0, 18, 126, 17, "#f0a82c", 10, "point", edge="#c97a14") + petals(0, 0, 18, 116, 17, "#f7c93c", 0, "point", edge="#d9941c") + '<circle r="66" fill="#4f3018"/>' + seeds
clock = at(376, 150, 0, line("M0 0 C4 70 -4 130 0 190", 5, "#a8b87c") + "".join(line(f"M0 0 L{44 * cos(radians(a)):.0f} {44 * sin(radians(a)):.0f}", 2, "#cfd6c9") + at(44 * cos(radians(a)), 44 * sin(radians(a)), a + 90, line("M0 0 L-8 -10 M0 0 V-12 M0 0 L8 -10", 2, "#ffffff")) for a in range(-150, 200, 18)) + '<circle r="9" fill="#a88a5c"/>')
fluff = lambda x, y, r: at(x, y, r, line("M0 0 V20", 2.4, "#a88a5c") + line("M0 0 L-12 -11 M0 0 L-5 -15 M0 0 L5 -15 M0 0 L12 -11", 2.4, "#ffffff") + '<ellipse cy="22" rx="2.600" ry="5" fill="#7a5a34"/>')
daisy = lambda x, y, s: line(f"M{x} {y} V340", 5, "#7fae4c") + at(x, y, 0, petals(0, 0, 14, 34, 6, "#ffffff", 0, edge="#cfd6d9") + '<circle r="12" fill="#f7c93c"/>', s)
ART = f"""{outdoors("#bfe0f0", "#b0d49c", "#8fbc5c", "#7aa84c")}{line("M176 150 C184 220 172 280 178 340", 15, "#6f9c45")}{heart(180, 262, 64, .96, "#5f9c45")}{heart(176, 290, -66, .9, "#4f8f42")}{clock}{fluff(416, 60, 30)}{fluff(340, 50, 20)}{fluff(428, 110, 50)}{at(176, 148, 0, sun, .98)}{daisy(300, 276, .9)}{daisy(52, 286, .9)}{daisy(422, 296, .7)}"""
save(__file__, ART)
