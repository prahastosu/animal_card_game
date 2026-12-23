"""E. coli cut open: double membrane, looped DNA, ribosomes, pili and wavy flagella; one cell dividing."""
from math import cos, pi, sin
from random import Random

from _card import save

rnd = Random(7)  # fixed seed: the same card every run


def wave(x, y, angle, length, amp=7, period=34):
    pts = " ".join(f"{d:.1f},{amp * min(1, d / 25) * sin(2 * pi * d / period):.1f}" for d in range(0, length, 3))
    return f'<polyline transform="translate({x} {y}) rotate({angle})" points="{pts}"/>'


def cell(half, r, split=False):
    """A rod centred on 0,0 lying along x. `split` pinches the middle, as in a dividing cell."""
    waist = r * .45
    mid = f"C{-20} {-r} {-14} {-waist} 0 {-waist} C14 {-waist} 20 {-r}" if split else "L"
    mid2 = f"C20 {r} 14 {waist} 0 {waist} C-14 {waist} -20 {r}" if split else "L"
    outline = f"M{-half} {-r} L-34 {-r} {mid} 34 {-r} L{half} {-r} A{r} {r} 0 0 1 {half} {r} L34 {r} {mid2} -34 {r} L{-half} {r} A{r} {r} 0 0 1 {-half} {-r}Z"
    pili = "".join(f'<path d="M{x} {s * (r - 2)} l{rnd.uniform(-4, 4):.1f} {s * rnd.uniform(12, 18):.1f}"/>'
                   for x in range(-half, half + 1, 9) for s in (-1, 1) if not (split and abs(x) < 26))
    pili += "".join(f'<path d="M{s * (half + r * cos(a)):.1f} {r * sin(a):.1f} l{s * 14 * cos(a):.1f} {14 * sin(a):.1f}"/>'
                    for a in (-1.1, -.55, 0, .55, 1.1) for s in (-1, 1))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.200"/>' for x, y in
                   ((rnd.uniform(-half - r * .4, half + r * .4), rnd.uniform(-r * .66, r * .66)) for _ in range(70))
                   if not (split and abs(x) < 26))
    centres = (-half * .62, half * .62) if split else (0,)
    span = half * .34 if split else half * .72
    dna = "".join('<path d="M' + " L".join(
        f"{cx + span * cos(t) * (1 + .22 * sin(7 * t)):.1f} {r * .42 * sin(t) * (1 + .5 * cos(9 * t)):.1f}"
        for t in (2 * pi * i / 140 for i in range(140))) + 'Z"/>' for cx in centres)
    return f"""<g stroke="#c23a66" stroke-width="2" stroke-linecap="round">{pili}</g>
<path d="{outline}" fill="#e0527f" stroke="#a82652" stroke-width="5"/>
<path d="{outline}" fill="#f590ae" transform="scale({1 - 7 / (half + r):.3f} {1 - 7 / r:.3f})"/>
<g fill="#b8325f">{dots}</g><g fill="none" stroke="#5b2a86" stroke-width="3" stroke-linejoin="round">{dna}</g>"""


ART = f"""
<g fill="none" stroke="#c23a66" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
  {wave(92, 128, 168, 100)}{wave(90, 140, 150, 110)}{wave(104, 152, 128, 120)}{wave(98, 116, 190, 100)}
  {wave(376, 262, -28, 90)}{wave(380, 274, 4, 80)}
</g>
<g transform="translate(200 104) rotate(-14)">{cell(82, 44)}</g>
<g transform="translate(276 244) rotate(10)">{cell(82, 34, split=True)}</g>
"""
save(__file__, ART)
