"""Green turtle swimming, seen from above: heart-shaped shell with 5 vertebral and 4 + 4 costal scutes."""
from _card import save

SHELL = "M0 -104 C46 -104 82 -66 82 -14 C82 40 40 92 0 116 C-40 92 -82 40 -82 -14 C-82 -66 -46 -104 0 -104Z"
FRONT = "M54 -74 C92 -104 138 -96 164 -46 C176 -20 180 6 176 26 C160 2 138 -22 112 -34 C92 -42 74 -40 60 -44Z"
REAR = "M40 72 C62 74 84 92 90 122 C84 134 70 132 60 122 C48 112 36 98 26 92Z"
scales = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .72}" transform="rotate({a} {x} {y})"/>' for x, y, r, a in [
    (80, -72, 10, 10), (102, -76, 11, 10), (124, -68, 11, 30), (142, -50, 10, 50), (156, -28, 9, 60), (166, -5, 7, 70),
    (84, -54, 8, 10), (104, -54, 9, 20), (123, -44, 8, 35), (140, -26, 7, 50), (155, -7, 5, 60),
    (50, 88, 7, 40), (64, 100, 8, 50), (76, 116, 7, 60)])
vertebral = ["M-17 -84 H17 L26 -62 L16 -44 H-16 L-26 -62Z", "M-16 -40 H16 L27 -20 L16 0 H-16 L-27 -20Z",
             "M-16 4 H16 L25 23 L14 42 H-14 L-25 23Z", "M-14 46 H14 L20 62 L10 78 H-10 L-20 62Z", "M-10 82 H10 L13 94 L0 106 L-13 94Z"]
costal = ["M22 -84 C42 -80 56 -66 62 -50 L36 -36 L21 -42 L31 -62Z", "M64 -45 C70 -30 71 -14 69 2 L36 3 L21 -1 L32 -20 L21 -38 L37 -32Z",
          "M68 7 C64 24 57 39 48 52 L31 44 L19 42 L30 23 L21 4 L36 8Z", "M45 57 C37 68 28 78 17 87 L14 80 L25 62 L18 47 L30 49Z"]

ART = f"""
<g fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="4" stroke-linecap="round">
  <path d="M22 70 q16 -12 32 0 t32 0 M332 290 q16 -12 32 0 t32 0 M44 262 q12 -9 24 0 t24 0"/></g>
<g transform="translate(212 172) rotate(38) scale(.98)">
  <g id="half">
    <path d="{FRONT}" fill="#e6dcae"/><path d="{REAR}" fill="#e6dcae"/>
    <g fill="#6d6a35">{scales}</g>
  </g>
  <use href="#half" transform="scale(-1 1)"/>
  <path d="M-8 104 L0 130 L8 104Z" fill="#d6ca94"/>
  <path d="M-22 -92 C-24 -112 -30 -128 -25 -146 C-20 -162 -10 -168 0 -169 C10 -168 20 -162 25 -146 C30 -128 24 -112 22 -92Z" fill="#e6dcae"/>
  <g fill="#6d6a35">
    <path d="M-9 -160 H9 L12 -148 L0 -142 L-12 -148Z M0 -138 L12 -143 L16 -130 L8 -121 H-8 L-16 -130 L-12 -143Z"/>
    <path d="M17 -127 L23 -136 L23 -122 L17 -114 L11 -119Z M-17 -127 L-23 -136 L-23 -122 L-17 -114 L-11 -119Z"/>
  </g>
  <circle cx="21" cy="-147" r="4.600" fill="#1d1a14"/><circle cx="-21" cy="-147" r="4.600" fill="#1d1a14"/>
  <circle cx="22" cy="-148.500" r="1.300" fill="#fff"/><circle cx="-20" cy="-148.500" r="1.300" fill="#fff"/>
  <path d="{SHELL}" fill="#3f5a2a"/>
  <path d="{SHELL}" fill="none" stroke="#a9a55c" stroke-width="9" stroke-dasharray="19 3"/>
  <g fill="#7b8f3c">{"".join(f'<path d="{d}"/>' for d in vertebral)}</g>
  <g id="cos" fill="#66802f">{"".join(f'<path d="{d}"/>' for d in costal)}</g>
  <use href="#cos" transform="scale(-1 1)"/>
  <g fill="none" stroke="#b9bf66" stroke-width="2.200" stroke-linecap="round">
    <path d="M0 -80 V-68 M-8 -78 L-12 -68 M8 -78 L12 -68 M0 -36 V-22 M-8 -35 L-13 -24 M8 -35 L13 -24 M0 8 V22 M-8 9 L-12 20 M8 9 L12 20 M0 50 V62"/>
    <path id="ray" d="M30 -58 L46 -60 M32 -52 L48 -50 M34 -20 L56 -26 M34 -14 L58 -12 M32 22 L52 18 M32 28 L48 32 M26 62 L34 60"/>
    <use href="#ray" transform="scale(-1 1)"/>
  </g>
</g>
"""
save(__file__, ART)
