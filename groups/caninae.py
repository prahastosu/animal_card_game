"""Grey wolf howling from a rock with its head thrown back."""
from _mammal import *

FUR = fur("#8b8a8c")
WHITE = "#f1ebe0"
BODY = [(150, 214, 38), (176, 186, 43), (212, 150, 41), (242, 118, 33), (262, 92, 25)]
TAIL = [(132, 236, 14), (96, 252, 18), (62, 246, 15), (34, 228, 4)]
ART = f"""<circle cx="96" cy="78" r="46" fill="#fdf3d0"/><circle cx="82" cy="66" r="9" fill="#ecdcab"/><circle cx="110" cy="90" r="11" fill="#ecdcab"/><circle cx="112" cy="58" r="6" fill="#ecdcab"/>
{shaded("rock", "M20 350 C26 300 60 262 130 256 C200 248 280 250 330 268 C380 284 400 310 410 350Z", "#b7adb0", "#938a90", "#6b636b", line("M90 288 l30 18 l-6 30 M330 288 l16 24 M210 300 h40", 3, "#756c74"))}
{tailed("tail", TAIL, FUR, '<path d="M20 200 H56 V270 H20Z" fill="#4b494c"/>')}
{paw("af", [(246, 146), (268, 200), (276, 248)], 17, far(FUR), claws="#33302f")}
{trunk("body", BODY, FUR, WHITE, '<path d="M120 170 C150 140 190 110 226 84 L250 70 C240 110 200 150 150 190Z" fill="#5f5d61"/>', low=.95)}
{shaded("h", tube((166, 218, 35), (208, 236, 21), (188, 250, 13)), *FUR)}{at(196, 262, 0, shaded("hp", "M-26 0 C-26 -16 -4 -20 14 -18 C32 -18 40 -10 40 0Z", *fur("#b9b2aa")) + line("M20 -1 v-7 M30 -1 v-6", 2, "#5f5d61"))}
{paw("a", [(222, 144), (242, 200), (240, 256)], 25, FUR, end=fur("#b9b2aa"), claws="#33302f")}
{at(276, 72, -52, shaded("jaw", "M-8 12 C10 16 28 22 48 30 C54 36 48 42 40 40 C20 38 -2 32 -16 22Z", *far(FUR)) + '<path d="M-2 10 L58 8 L44 32 C26 26 10 18 -2 10Z" fill="#7a2f30"/>' + shaded("head", "M-34 -12 C-30 -34 -4 -40 14 -30 C26 -24 34 -18 50 -14 L70 -10 C78 -6 78 4 72 10 C52 14 34 12 16 16 C-4 26 -38 18 -34 -12Z", *FUR, f'<path d="M4 4 C22 -8 50 -8 84 -4 V30 H-10Z" fill="{WHITE}"/>') + ear("e", -26, -20, -56, 11, 30, FUR, "#d9b5a6", .8) + line("M8 -11 Q16 -5 25 -10", 3.200, "#2b2624") + nose(72, -6, 6.500, "#231d1c"), 1.06)}"""
save(__file__, ART)
