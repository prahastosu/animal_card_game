"""Apes together: gibbon on a branch, orangutan, gorilla, chimpanzee and human on the ground."""
from _group import *

ART = f"""{outdoors()}{line("M-10 26 C120 18 300 34 460 20", 15, "#6b4a30")}{foliage(20, 26, 160, 50, 24)}{foliage(420, 22, 200, 50, 24)}{foliage(300, 28, 170, 40, 20)}
{member("hylobatidae", 176, 158, 144)}{member("gorillini", 240, 288, 150)}{member("hominina", 390, 296, 212)}{member("ponginae", 92, 304, 142)}{member("panina", 290, 316, 112)}"""
save(__file__, ART)
