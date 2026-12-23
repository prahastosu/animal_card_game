"""Red mushroom, morels, yellow jelly fungus, blue mould and black pin mould."""
from _group import *

ART = f"""{field(134, *FOREST)}
{member("agaricomycetes", 126, 166, 140)}{member("pezizomycetes", 338, 166, 140)}
{member("tremellomycetes", 92, 320, 82)}{member("eurotiomycetes", 241, 320, 82)}{member("mucorales", 372, 320, 82)}"""
save(__file__, ART)
