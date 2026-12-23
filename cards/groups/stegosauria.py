"""Stegosaurus: high arched back with two rows of kite plates, four tail spikes, tiny low head."""
from _dinosaur import *

BODY = [(44, 122, 4), (72, 148, 11), (106, 160, 23), (150, 150, 44), (206, 162, 54), (262, 190, 42), (306, 214, 22), (340, 226, 14)]
HEAD = "M-14 -12 C0 -22 18 -20 34 -13 C50 -8 62 0 66 7 C68 14 62 17 54 16 C38 17 18 19 2 18 C-16 14 -20 -2 -14 -12Z"
sizes = [20, 34, 50, 64, 66, 54, 38, 24]
edge = back(BODY, 14, 64, 1)


def plates(shift, tones, tag):
    out = ""
    for i, s in enumerate(sizes):
        x, y, a = edge[min(len(edge) - 1, i * 6 + shift)]
        out += at(x, y, a, shaded(f"{tag}{i}", f"M-8 {-s * .2:.0f} L{s * .45:.0f} {-s * .42:.0f} L{s} 0 L{s * .45:.0f} {s * .42:.0f} L-8 {s * .2:.0f}Z", *tones, line(f"M0 0 L{s * .8:.0f} 0", 2)))
    return out


ART = f"""{ground()}
{column("hf", (184, 184), (200, 238), (192, 291), 28, far=True)}{column("ff", (286, 210), (300, 250), (294, 292), 19, far=True)}
{plates(4, STONE_FAR, "q")}{spike(52, 124, 216, 42, 6, STONE_FAR)}{spike(66, 134, 246, 42, 6, STONE_FAR)}
{plates(1, ("#b7ad97", "#857b67", "#665d4b"), "p")}
{body("body", BODY)}{spike(50, 128, 186, 44, 6)}{spike(64, 146, 160, 46, 6)}
{column("h", (152, 176), (168, 238), (154, 293), 38)}{column("f", (258, 212), (266, 252), (258, 294), 24)}
{at(344, 226, 8, shaded("head", HEAD, *STONE, '<path d="M48 -14 L76 0 V26 H50 C54 12 52 0 48 -14Z" fill="#5f5747"/>') + line("M60 13 C46 12 34 13 22 12") + eye(18, -6, 5) + '<ellipse cx="55" cy="2" rx="2.200" ry="1.500" fill="#2f2a1e"/>', .98)}"""
save(__file__, ART)
