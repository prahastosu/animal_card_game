"""Mushroom, morels, jelly fungus, lichen and bread made with yeast."""
from _group import *

ART = f"""{field(134, *FOREST)}
{member("agaricomycetes", 126, 166, 140)}{member("pezizomycetes", 338, 166, 140)}
{member("tremellomycetes", 86, 320, 76)}{member("lecanoromycetes", 220, 320, 61)}{member("saccharomycotina", 357, 320, 76)}"""
save(__file__, ART)
