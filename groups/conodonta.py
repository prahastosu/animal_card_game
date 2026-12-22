"""Conodont animal: finger-long eel with goggle eyes and the first teeth with enamel."""
from _fish import *

P = [(34, 226, 3), (78, 202, 13), (128, 214, 20), (184, 222, 23), (238, 192, 24), (290, 156, 24), (328, 134, 23), (352, 126, 18)]
bars = lambda s: line(" ".join(f"M{x + nx * r + ny * 6:.1f} {y + ny * r - nx * 6:.1f} L{x - ny * 5:.1f} {y + nx * 5:.1f} L{x - nx * r + ny * 6:.1f} {y - ny * r - nx * 6:.1f}" for x, y, r, nx, ny in s), 2.8, DARK)
ART = f"""{sea(28)}{bubbles(404, 84)}{ground(tufts=())}
{edge("d", P, 0, 26, 20, STONE_FAR, rays=2)}{edge("v", P, 0, 18, 16, STONE_FAR, side=-1, rays=2)}
{shaded("body", tube(*P), *STONE, bars(smooth(P)[8:52:4]))}
{shaded("low", tube((326, 142, 16), (352, 146, 11), (366, 146, 7)), *STONE_FAR)}<path d="M340 134 L372 132 L368 152 C356 156 346 152 340 146Z" fill="#4a4030"/>{fangs([(350, 134, 11), (358, 134, 13), (366, 133, 11), (354, 154, -9), (362, 154, -10)], w=3)}
{shaded("snout", tube((300, 146, 20), (338, 126, 20), (374, 122, 9)), *STONE)}
<circle cx="350" cy="114" r="19" fill="{DARK}"/><circle cx="351" cy="114" r="15" fill="#ddd3bd"/><circle cx="354" cy="114" r="9" fill="{INK}"/><circle cx="358" cy="110" r="3" fill="#fff"/>
{at(92, 110, 0, '<circle r="46" fill="#f3f1ec" stroke="#a39982" stroke-width="4"/>' + shaded("tooth", "M-34 14 C-20 8 -12 4 -8 -2 L-6 -30 L4 -2 L10 -16 L14 2 L21 -8 L24 8 L31 2 L34 16 C14 26 -14 26 -34 14Z", *HORN))}"""
save(__file__, ART)
