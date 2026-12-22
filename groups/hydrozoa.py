"""Portuguese man o' war sailing on its gas bag: not one animal but a whole crew."""
from _soft import *
from _feather import swell

BLU = ("#e6d9ff", "#7a8fe8", "#4a56b8")
curl = lambda x, h, c, w: line(f"M{x} 150 " + " ".join(f"q{9 if i % 2 else -9} 6 0 12" for i in range(h)), w, c)
ART = f"""<rect width="448" height="333" fill="#e3f1fa"/>{swell(132, "#6fb4d9")}{curl(150, 13, "#4a56b8", 5)}{curl(178, 15, "#5f6fd9", 5)}{curl(296, 12, "#4a56b8", 5)}{curl(270, 15, "#5f6fd9", 5)}{curl(236, 16, "#4a56b8", 6)}{curl(206, 14, "#7a5ac0", 7)}
{"".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="18" fill="{c}"/>' for x, y, c in ((156, 152, "#5f6fd9"), (178, 162, "#8a6ad0"), (202, 166, "#5f6fd9"), (226, 170, "#c08ad9"), (250, 166, "#5f6fd9"), (274, 160, "#8a6ad0"), (296, 150, "#5f6fd9")))}
{shaded("float", "M108 140 C100 104 150 58 214 46 C268 36 322 74 346 112 C356 128 344 146 322 148 C260 160 140 160 108 140Z", *BLU, shine("M142 112 C160 88 190 74 216 70", 10, .55))}{shaded("sail", "M146 82 C166 40 216 18 262 30 C290 38 314 60 328 86 C300 66 266 58 236 60 C202 62 170 70 146 82Z", *fur("#e88ad0"), line("M178 66 L186 44 M206 60 L212 34 M234 58 L238 30 M262 60 L268 36 M290 68 L296 52", 4, "#b8569c"))}
{at(252, 262, 30, shaded("fish", "M34 0 C16 -16 -16 -16 -32 0 L-50 -13 C-45 -4 -45 4 -50 13 L-32 0 C-16 16 16 16 34 0Z", *fur("#c9d9e0")) + line("M18 -7 l8 8 M26 -7 l-8 8", 2.6, "#26323a"))}{line("M236 250 q20 -6 30 14", 6, "#4a56b8")}<path d="M0 132 Q28 122 56 132 T112 132" fill="none" stroke="#fff" stroke-width="4"/><path d="M336 132 Q364 122 392 132 T448 132" fill="none" stroke="#fff" stroke-width="4"/>"""
save(__file__, ART)
