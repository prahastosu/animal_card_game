"""Sinosauropteryx: small and fuzzy, long ringed tail, dark mask, chasing a dragonfly."""
from _card import STONE, STONE_FAR, ground, save, shaded, smooth
from _theropod import arm, at, body, eye, fuzz, leg, line

BODY = [(26, 60, 5), (44, 100, 6), (80, 136, 7), (128, 160, 10), (176, 172, 20), (222, 178, 24), (262, 166, 18), (288, 142, 12), (302, 122, 11)]
s = smooth(BODY)
rings = "".join(f'<path d="M{" L".join(f"{x + k * nx * 14:.1f} {y + k * ny * 14:.1f}" for k in (1, -1) for x, y, r, nx, ny in (s[i:i + 3] if k > 0 else s[i:i + 3][::-1]))}Z" fill="#665d4b"/>' for i in range(0, 34, 5))
HEAD = "M-14 -14 C0 -28 26 -28 42 -20 C58 -14 72 -6 80 0 C84 5 80 10 74 10 C52 12 32 15 14 18 C-6 18 -18 4 -14 -14Z"
FLY = '<g fill="#d6cdb9" stroke="#857b67" stroke-width="1.500"><ellipse cx="-8" cy="-14" rx="5" ry="15" transform="rotate(-18)"/><ellipse cx="6" cy="-14" rx="5" ry="15" transform="rotate(16)"/></g><path d="M-26 6 L10 0" stroke="#5f5747" stroke-width="4.500" stroke-linecap="round"/><circle cx="13" cy="-1" r="5" fill="#4a4336"/>'
ART = f"""{ground(tufts=((22, 84, -14), (40, 110, 10), (56, 66, 16), (392, 70, -14), (410, 104, 9), (428, 60, 14)))}
{leg("far", (212, 188), (240, 216), (222, 252), (250, 287), 17, far=True)}
{arm("arm2", (266, 184), (280, 198), (300, 194), 6, 3, reach=7, nail=8, far=True)}
{body("body", BODY, rings, fuzz(BODY, 5))}
{leg("near", (184, 182), (208, 220), (174, 250), (188, 287), 21)}
{at(302, 114, 0, shaded("head", HEAD, *STONE, '<path d="M4 -22 C16 -28 40 -24 50 -14 C46 0 30 6 18 2 C8 -2 2 -12 4 -22Z" fill="#5f5747"/>') + line("M74 9 C54 10 38 12 24 14") + eye(26, -10, 6.5, False) + '<ellipse cx="73" cy="1" rx="2.200" ry="1.500" fill="#2f2a1e"/>', .98)}
{arm("arm", (256, 186), (262, 206), (282, 210), 7, 3, reach=8, nail=9)}
{at(412, 78, -14, FLY, 1)}"""
save(__file__, ART)
