"""Small crested Guanlong beside Tyrannosaurus."""
from _group import *

ART = f"""{field(200, *GREY)}
{member("tyrannosaurinae", 160, 232, 200)}
{member("basal-tyrannosauroidea", 350, 314, 100, flip=True)}"""
save(__file__, ART)
