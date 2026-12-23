"""Trilobite crossing the sea floor: three lobes, a head shield with cheek spines, crystal eyes."""
from _bug import *

ribs = "".join(line(f"M{s * 18} {y} Q{s * w * .7:.0f} {y - 4} {s * w:.0f} {y + 13}", 8, "#a39982") + line(f"M{s * 18} {y - 3} Q{s * w * .6:.0f} {y - 7} {s * w * .9:.0f} {y + 5}", 2.4, "#c2b9a4") for i, y in enumerate(range(-34, 98, 12)) for s in (1, -1) for w in (82 - i * i * .5,))
ART = f"""{floor(DUST)}{at(224, 172, 28, f'''{line("M-18 -134 C-30 -160 -60 -166 -76 -150 M18 -134 C30 -160 60 -166 76 -150", 4, "#766d59")}
{shaded("body", tube((0, -46, 76), (0, 0, 74), (0, 60, 56), (0, 104, 30)), "#857b67", "#70675a", "#554d40")}{ribs}
{shaded("axis", tube((0, -44, 24), (0, 30, 20), (0, 116, 9)), *STONE, line(" ".join(f"M-24 {y} q24 8 48 0" for y in range(-28, 116, 12)), 3, "#766d59"))}
{shaded("head", "M-84 -40 C-98 -104 -50 -142 0 -142 C50 -142 98 -104 84 -40 L98 40 L70 -34 C40 -48 -40 -48 -70 -34 L-98 40Z", *STONE, line("M-78 -48 C-84 -98 -44 -130 0 -130 C44 -130 84 -98 78 -48", 3, "#a39982"))}
{oval("nose", 0, -88, 27, 40, HORN, line("M-24 14 q24 10 48 0 M-26 -4 q26 10 52 0", 3, "#a39982"))}
{facet(-48, -84, 11, 18, "#3b3529", 14)}{facet(48, -84, 11, 18, "#3b3529", -14)}''', .98)}"""
save(__file__, ART)
