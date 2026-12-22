"""Koala hugging a gum tree: fluffy round ears, big black nose, sleepy eyes."""
from _mammal import *

FUR = fur("#9aa0a6")
PALE = "#f3efe9"
bark = shaded("tree", "M262 333 C270 220 262 120 270 0 H346 C338 120 350 220 354 333Z", "#e6d5bb", "#cbb392", "#9c8262", line("M290 40 q-8 50 2 90 M316 150 q8 50 -2 90 M296 230 q-6 40 2 70 M330 30 q6 30 0 60", 3, "#b0966f"))


def gum(x, y, rot, s=1.0):
    return at(x, y, rot, '<path d="M0 0 C20 -16 56 -14 74 4 C52 14 20 14 0 0Z" fill="#7fa06a"/><path d="M4 0 C26 -4 48 -2 66 3" fill="none" stroke="#5c7d4a" stroke-width="2"/>', s)


ART = f"""{line("M330 70 C370 58 404 60 440 40", 9, "#b0966f")}{gum(386, 58, 40)}{gum(410, 54, 86, .9)}{gum(420, 46, -20, .9)}{gum(366, 62, 100, .9)}
{shaded("hf", tube((200, 256, 22), (250, 270, 15), (288, 258, 11)), *far(FUR))}{bark}
{shaded("body", "M132 144 C164 118 220 126 246 160 C270 196 270 254 246 288 C220 312 160 312 132 288 C100 254 98 178 132 144Z", *FUR, f'<path d="M214 150 C254 170 274 230 244 296 L300 300 V140Z" fill="{PALE}"/>')}
{shaded("a", tube((168, 176, 24), (230, 198, 18), (296, 182, 14)), *FUR)}{"".join(claw(x, y, a, 13, 3.4, "#3a3432") for x, y, a in ((304, 174, -8), (308, 182, 4), (304, 191, 14)))}
{shaded("h", tube((164, 262, 34), (226, 272, 22), (286, 288, 15)), *FUR)}{"".join(claw(x, y, a, 13, 3.4, "#3a3432") for x, y, a in ((296, 281, -8), (300, 289, 4), (296, 298, 14)))}
{at(186, 106, -6, ear("e1", -46, -14, -46, 26, 44, FUR, PALE) + ear("e2", 46, -14, 46, 26, 44, FUR, PALE) + shaded("head", "M0 -52 C32 -52 54 -30 54 -2 C54 30 32 48 0 48 C-32 48 -54 30 -54 -2 C-54 -30 -32 -52 0 -52Z", *FUR, f'<path d="M-34 30 C-14 18 14 18 34 30 L20 52 H-20Z" fill="{PALE}"/>') + look(-27, -4, 5.400, "#8a5a2c", "#2a2422") + look(27, -4, 5.400, "#8a5a2c", "#2a2422") + '<path d="M0 -14 C12 -14 14 4 13 16 C10 26 -10 26 -13 16 C-14 4 -12 -14 0 -14Z" fill="#2f2a2c"/><path d="M-5 -8 C-2 -11 3 -11 6 -8" fill="none" stroke="#7b7478" stroke-width="3" stroke-linecap="round"/>' + line("M-14 32 Q0 40 14 32", 2.400, "#5d5a5c"))}"""
save(__file__, ART)
