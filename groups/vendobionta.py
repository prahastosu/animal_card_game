"""Ediacaran seabed: quilted Dickinsonia, the frond Charnia, and small Spriggina, none quite like anything alive."""
from _soft import *

half = "".join(line(f"M4 {-88 + i * 9:.0f} Q{w * .6:.0f} {-94 + i * 9.5:.0f} {w:.0f} {-104 + i * 11.5:.0f}", 7, "#a39982" if i % 2 else "#8c826c") for i in range(20) for w in (92 * sin(pi * (i + 1.6) / 22) ** .55,))
dick = shaded("body", "M0 -112 C56 -112 98 -62 98 4 C98 70 54 116 0 116 C-54 116 -98 70 -98 4 C-98 -62 -56 -112 0 -112Z", *STONE, flip(half) + line("M0 -100 V108", 6, "#d9d2c3"))
charnia = line("M0 60 V-150", 8, "#8c826c") + "".join(at(0, -i * 19, 0, f'<path d="M0 0 C{k * 12} -16 {k * 32} -26 {k * w} -34 C{k * w * .9:.0f} -10 {k * 20} 6 0 8Z" fill="{"#b7ad9b" if i % 2 else "#a39982"}"/>' + line(f"M{k * 8} -2 L{k * w * .8:.0f} -24", 2.4, "#766d59")) for i in range(8) for k in (1, -1) for w in (50 - abs(i - 2.5) * 6,)) + '<circle cy="66" r="17" fill="#8c826c"/>'
sprig = lambda x, y, r: at(x, y, r, "".join(line(f"M0 {b} L{k * (17 - i * 1.4):.0f} {b + 5}", 5, "#8c826c") for i, b in enumerate(range(-12, 40, 7)) for k in (1, -1)) + '<path d="M-20 -14 C-18 -36 18 -36 20 -14 C8 -20 -8 -20 -20 -14Z" fill="#766d59"/>' + line("M0 -18 V40", 3, "#d9d2c3"))
ART = f"""{floor(DUST)}{at(160, 172, -24, dick, 1.12)}{at(352, 190, 16, charnia, 1.05)}{sprig(290, 58, 110)}{sprig(276, 294, 60)}"""
save(__file__, ART)
