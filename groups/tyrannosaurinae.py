"""Tyrannosaurus rex facing us: broad skull, forward-looking eyes, two-fingered arms, tail swinging behind."""
from _card import STONE, STONE_FAR, ground, save, shaded, tube
from _theropod import CREAM, INK, at, claw, line, teeth

TAIL = tube((30, 92, 2), (70, 104, 10), (116, 128, 20), (164, 156, 32), (210, 176, 44))
TORSO = "M224 96 C276 96 306 134 306 178 C306 218 272 244 224 244 C176 244 142 218 142 178 C142 134 172 96 224 96Z"
SKULL = "M224 18 C254 16 284 26 296 48 C304 64 300 86 290 100 C282 112 276 122 270 138 C262 152 244 158 224 158 C204 158 186 152 178 138 C172 122 166 112 158 100 C148 86 144 64 152 48 C164 26 194 16 224 18Z"
JAW = "M178 130 C182 164 198 184 224 184 C250 184 266 164 270 130 C254 142 194 142 178 130Z"


def side(tag, art):
    """Draw the right half and mirror it, so the face is symmetrical."""
    return f'<g id="{tag}">{art}</g><use href="#{tag}" transform="matrix(-1 0 0 1 448 0)"/>'


toes = "".join(f'<path d="{tube((276, 274, 9), (x, 288, 8))}" fill="{c}"/>{claw(x, 288, 78, 13, 5)}' for x, c in ((258, STONE[2]), (298, STONE[2]), (278, STONE[1])))
limb = shaded("leg", tube((272, 192, 36), (292, 226, 24), (278, 252, 14), (276, 276, 12)), *STONE) + toes
arm = (claw(268, 226, 100, 11, 3.5) + claw(260, 226, 118, 11, 3.5)
       + shaded("arm", tube((278, 194, 10), (284, 212, 7), (266, 226, 5)), *STONE))
face = (line("M236 60 C246 50 262 48 280 54", 7, "#5f5747") + '<circle cx="262" cy="68" r="10" fill="#5f5747"/><circle cx="261" cy="68" r="7" fill="#ddd3bd"/><circle cx="259" cy="68" r="4" fill="#2f2a1e"/><circle cx="261" cy="65.500" r="1.500" fill="#fff"/>'
        + '<ellipse cx="236" cy="118" rx="4.500" ry="6" transform="rotate(24 236 118)" fill="#2f2a1e"/>'
        + line("M246 84 C252 96 254 108 252 118 M282 84 C278 96 272 104 268 112", 3)
        + '<path d="M228 32 C236 28 246 30 250 38 C244 42 234 42 228 38Z M228 50 C234 47 240 50 241 56 C236 60 230 58 228 54Z" fill="#8c826c"/>')

ART = f"""{ground()}
{shaded("tail", TAIL, *STONE_FAR)}
{side("limb", limb)}
{shaded("torso", TORSO, *STONE, f'<path d="M224 120 C262 120 272 170 266 250 H182 C176 170 186 120 224 120Z" fill="{CREAM}"/>' + line("M190 206 Q224 216 258 206 M188 222 Q224 232 260 222", 2.4, "#b7ad97"))}
{side("arms", arm)}
{shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b")}
<path d="M182 136 C188 160 204 172 224 172 C244 172 260 160 266 136Z" fill="#4a4336"/><path d="M200 166 C206 154 242 154 248 166 C240 173 208 173 200 166Z" fill="#8c7f72"/>
{teeth(200, 170, 248, 170, 6, -9)}{teeth(184, 140, 206, 151, 3, 13)}{teeth(206, 152, 242, 152, 5, 12)}{teeth(242, 151, 264, 140, 3, 13)}
{shaded("skull", SKULL, *STONE, '<path d="M208 60 C214 90 206 120 204 160 H244 C242 120 234 90 240 60 C236 44 212 44 208 60Z" fill="#b3a992"/>')}
{side("face", face)}"""
save(__file__, ART)
