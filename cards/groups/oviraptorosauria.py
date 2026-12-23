"""Citipati brooding: crested parrot-like head, feathered arms spread over a ring of eggs."""
from _card import STONE, ground, save, shaded
from _theropod import body, eye, feathers, fuzz, at, line

BODY = [(84, 196, 6), (120, 204, 16), (166, 200, 34), (216, 194, 38), (258, 170, 24), (276, 134, 13), (276, 98, 10), (288, 70, 10)]
HEAD = "M-12 -12 C-10 -40 4 -56 24 -56 C38 -54 42 -40 44 -28 C58 -24 68 -10 66 6 C64 18 56 22 50 14 C42 16 34 22 16 20 C-6 18 -14 4 -12 -12Z"
NEST = "M44 304 C60 264 120 250 212 250 C306 250 372 264 392 304Z"
eggs = "".join(at(x, y, a, shaded(f"egg{i}", "M-26 0 C-24 -14 10 -16 26 0 C10 16 -24 14 -26 0Z", "#efeadf", "#ddd5c5", "#b7ad9b", '<circle cx="-8" cy="-3" r="2" fill="#a69c88"/><circle cx="6" cy="3" r="2" fill="#a69c88"/><circle cx="10" cy="-5" r="1.500" fill="#a69c88"/>'))
               for i, (x, y, a) in enumerate(((78, 264, 160), (108, 270, 150), (142, 276, 120), (180, 278, 100), (218, 279, 86), (256, 278, 74), (292, 274, 52), (326, 268, 30), (354, 262, 18))))
ART = f"""{ground(tufts=((14, 30, -7), (28, 40, 4), (410, 40, 5), (424, 26, 8)))}
{shaded("nest", NEST, "#b5ac9b", "#968d7b", "#776d5b")}
{eggs}
{feathers(262, 206, 14, 74, 8, 96, 14, ("#665d4b", "#70675a"))}
{feathers(92, 198, 164, 236, 9, 62, 11)}
{body("body", BODY, outline=fuzz(BODY, 6))}
{at(284, 66, 4, shaded("head", HEAD, *STONE, '<path d="M4 -60 C10 -42 26 -34 44 -28 L50 -70Z" fill="#776c57"/><path d="M46 -34 C44 -16 46 2 38 24 H72 V-30Z" fill="#5f5747"/>') + line("M52 12 C46 8 40 10 32 12", 2.4, "#4a4336") + eye(20, -10, 6) + '<ellipse cx="50" cy="-13" rx="2.400" ry="1.600" fill="#2f2a1e"/>', .92)}
{feathers(214, 194, 26, 158, 15, 88, 17, taper=.12)}{shaded("shoulder", "M190 178 C206 160 238 164 244 186 C246 204 230 214 212 212 C194 210 182 194 190 178Z", *STONE)}{feathers(216, 180, 24, 160, 13, 62, 15, ("#a39982", "#b3a992"))}"""
save(__file__, ART)
