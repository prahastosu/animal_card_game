"""Chambered nautilus jetting along backwards, trailing ninety plain tentacles under a leathery hood."""
from _soft import *

shell, (lx, ly, lr) = coil("shell", 176, 144, 122, 3, 2.4, 62, ("#fffaf0", "#f7ead2", "#c9ad84"), turn=-1)
back = "".join(f'<path d="M{176 + a * cos(radians(d)):.0f} {144 + a * sin(radians(d)):.0f} Q{176 + b * .8 * cos(radians(d + 9)):.0f} {144 + b * .8 * sin(radians(d + 9)):.0f} {176 + b * cos(radians(d + 6)):.0f} {144 + b * sin(radians(d + 6)):.0f} L{176 + b * cos(radians(d + 17)):.0f} {144 + b * sin(radians(d + 17)):.0f} Q{176 + b * .8 * cos(radians(d + 16)):.0f} {144 + b * .8 * sin(radians(d + 16)):.0f} {176 + a * cos(radians(d)):.0f} {144 + a * sin(radians(d)):.0f}Z" fill="#c4562c"/>'
               for d in range(100, 345, 24) for b in (122 * 3 ** (-(d - 62) / 360) + 6,) for a in (b * .5,))
shell = shell.replace("</g>", back + "</g>", 1)
arms = "".join(arm(lx + 26 + i % 3 * 4, ly - 18 + i * 8, -.32 + i * .15, [.006 * k, .02 * k, -.03 * k, .06 * k], 104 - abs(i - 4) * 6, 6.5, ("#f0c9a0", "#d9a070")[i % 2], 0) for i in range(9) for k in (1 if i > 4 else -1,))
ART = f"""{deep("#1c4a70", "#7fb4d4")}{arms}{shaded("face", f"M{lx - 30:.0f} {ly - 30:.0f} C{lx:.0f} {ly - 50:.0f} {lx + 36:.0f} {ly - 40:.0f} {lx + 42:.0f} {ly - 14:.0f} C{lx + 46:.0f} {ly + 14:.0f} {lx + 38:.0f} {ly + 44:.0f} {lx + 8:.0f} {ly + 48:.0f} C{lx - 24:.0f} {ly + 50:.0f} {lx - 40:.0f} {ly + 20:.0f} {lx - 30:.0f} {ly - 30:.0f}Z", *fur("#f0c9a0"))}<circle cx="176" cy="144" r="12" fill="#c9ad84"/>{shell}
{shaded("hood", f"M{lx - 16:.0f} {ly - 38:.0f} C{lx + 12:.0f} {ly - 58:.0f} {lx + 46:.0f} {ly - 46:.0f} {lx + 54:.0f} {ly - 14:.0f} C{lx + 38:.0f} {ly - 6:.0f} {lx + 14:.0f} {ly - 12:.0f} {lx - 4:.0f} {ly - 14:.0f}Z", *fur("#b8562c"), spots([(lx + 8, ly - 34, 4), (lx + 26, ly - 36, 3), (lx + 36, ly - 22, 4), (lx + 18, ly - 22, 3)], "#f7ead2"))}<circle cx="{lx + 18:.0f}" cy="{ly + 8:.0f}" r="13" fill="#fff6e6"/><circle cx="{lx + 18:.0f}" cy="{ly + 8:.0f}" r="5" fill="#241a18"/>{line(f"M{lx + 18:.0f} {ly + 10:.0f} v10", 3, "#241a18")}{line("M196 300 q-20 10 -40 6 M190 284 q-20 6 -38 0", 4, "#7fb4d4")}"""
save(__file__, ART)
