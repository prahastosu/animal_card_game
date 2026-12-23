"""Capuchin on a branch, ring-tailed lemur, mandrill and human."""
from _group import *

ART = f"""{field(214, *FOREST)}{bough("M-10 112 C80 104 160 112 230 100")}
{member("platyrrhini", 112, 110, 98)}{member("cercopithecinae", 236, 274, 124)}{member("lemuriformes", 84, 314, 126)}{member("hominina", 382, 308, 218)}"""
save(__file__, ART)
