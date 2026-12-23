"""The two branches of mammals that give birth: a kangaroo with her joey and a red deer."""
from _group import *

ART = f"""{field(214)}
{member("cervidae", 338, 300, 206, flip=True)}{member("macropodidae", 104, 306, 186)}{member("sciuridae", 236, 318, 72)}"""
save(__file__, ART)
