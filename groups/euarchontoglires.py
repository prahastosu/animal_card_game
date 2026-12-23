"""Ring-tailed lemur, hare, a squirrel on a branch and a mouse."""
from _group import *

ART = f"""{field(214, *FOREST)}{bough("M250 112 C320 104 390 112 460 98")}
{member("sciuridae", 350, 108, 96)}{member("lemuriformes", 112, 304, 226)}{member("lagomorpha", 352, 316, 164)}{member("myomorpha", 220, 318, 58)}"""
save(__file__, ART)
