"""Gliding colugo, treeshrew on a branch, chimpanzee and an extinct plesiadapiform."""
from _group import *

ART = f"""{field(214, *FOREST)}{bough("M220 112 C300 104 380 110 460 100")}
{member("dermoptera", 108, 176, 156)}{member("scandentia", 330, 108, 70)}{member("panina", 340, 314, 176)}{member("plesiadapiformes", 130, 316, 88)}"""
save(__file__, ART)
