"""Common octopus: eight tapering arms curled at the tips, suckers along the lower edge, slit pupils."""
from math import cos, pi, sin

from _card import save


def arm(x, y, heading, turns, length, width, fill, suckers):
    """Walk along a path whose heading follows `turns`, a list of radians-per-unit bends, narrowing to the tip."""
    n, left, right, dots = 90, [], [], []
    step = length / n
    for i in range(n + 1):
        t = i / n
        w = width * (1 - t) ** .8 + 1.5
        nx, ny = -sin(heading), cos(heading)
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
        if suckers and i % 5 == 2 and w > 2.6:
            side = suckers * w * .55
            dots.append(f'<circle cx="{x + nx * side:.1f}" cy="{y + ny * side:.1f}" r="{w * .3:.1f}"/>')
        heading += turns[min(int(t * len(turns)), len(turns) - 1)] * step
        x, y = x + cos(heading) * step, y + sin(heading) * step
    outline = " ".join(f"{a:.1f},{b:.1f}" for a, b in left + right[::-1])
    return f'<polygon points="{outline}" fill="{fill}" stroke="{fill}" stroke-linejoin="round"/><g fill="#ffd9bd">{"".join(dots)}</g>'


back = (arm(196, 188, pi * .86, [.012, -.012, -.022, -.05], 200, 13, "#a8431a", 0)
        + arm(252, 188, pi * .14, [-.012, .012, .022, .05], 200, 13, "#a8431a", 0))
front = (arm(196, 200, pi * .80, [-.006, .012, .016, .06], 215, 15, "#d9622b", -1)
         + arm(252, 200, pi * .20, [.006, -.012, -.016, -.06], 215, 15, "#d9622b", 1)
         + arm(204, 210, pi * .66, [.004, .014, -.02, -.07], 165, 15, "#d9622b", -1)
         + arm(244, 210, pi * .34, [-.004, -.014, .02, .07], 165, 15, "#d9622b", 1)
         + arm(216, 214, pi * .54, [.004, .01, .03, .09], 128, 14, "#e67438", -1)
         + arm(232, 214, pi * .46, [-.004, -.01, -.03, -.09], 128, 14, "#e67438", 1))
speckles = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [
    (204, 60, 6), (224, 48, 4), (246, 58, 7), (262, 80, 5), (190, 84, 5), (220, 78, 8), (244, 90, 4), (200, 106, 6), (232, 108, 5), (256, 108, 6), (214, 128, 4), (238, 130, 4)])

ART = f"""
{back}
{front}
<path d="M224 24 C266 24 286 58 282 94 C280 116 270 128 266 142 C268 164 272 188 262 208 C250 226 198 226 186 208
  C176 188 180 164 182 142 C178 128 168 116 166 94 C162 58 182 24 224 24Z" fill="#e67438"/>
<path d="M190 46 C176 60 174 84 180 100" fill="none" stroke="#f7a878" stroke-width="8" stroke-linecap="round"/>
<g fill="#c9521f">{speckles}</g>
<path d="M190 196 q8 14 14 2 M214 204 q10 14 20 0 M244 198 q8 12 14 -2" fill="none" stroke="#c9521f" stroke-width="3" stroke-linecap="round"/>
<g id="eye"><circle cx="258" cy="158" r="17" fill="#c9521f"/><circle cx="259" cy="158" r="12" fill="#fbe9b8"/><rect x="249" y="154.500" width="20" height="7" rx="3.500" fill="#1d1010"/><circle cx="264" cy="152" r="2.600" fill="#fff"/></g>
<use href="#eye" transform="matrix(-1 0 0 1 448 0)"/>
"""
save(__file__, ART)
